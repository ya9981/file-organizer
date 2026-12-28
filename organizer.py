"""
File Organizer — Dark GUI
Run: python organizer.py
"""
from pathlib import Path
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

try:
    import customtkinter as ctk
except ImportError:
    raise SystemExit("CustomTkinter is missing. Run: py -m pip install customtkinter")

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi"},
    "Audio": {".mp3", ".wav", ".ogg", ".m4a"},
    "Documents": {".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Programs": {".exe", ".msi"},
    "Code": {".py", ".js", ".html", ".css", ".json"},
}
ALL_EXTENSIONS = {ext for extensions in CATEGORIES.values() for ext in extensions}

class OrganizerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("File Organizer")
        self.geometry("780x610")
        self.minsize(680, 520)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.folder = tk.StringVar()
        self.dry_run = tk.BooleanVar(value=True)
        self.last_moves = []
        self._build_ui()

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)

        header = ctk.CTkFrame(self, corner_radius=14)
        header.grid(row=0, column=0, padx=20, pady=(20, 12), sticky="ew")
        ctk.CTkLabel(header, text="File Organizer", font=ctk.CTkFont(size=25, weight="bold")).pack(
            anchor="w", padx=18, pady=(14, 2))
        ctk.CTkLabel(header, text="Sort files into folders safely — with preview and undo.",
                     text_color="gray").pack(anchor="w", padx=18, pady=(0, 14))

        pick = ctk.CTkFrame(self, fg_color="transparent")
        pick.grid(row=1, column=0, padx=20, pady=8, sticky="ew")
        pick.grid_columnconfigure(0, weight=1)
        self.path_entry = ctk.CTkEntry(pick, textvariable=self.folder,
                                      placeholder_text="Choose a folder to organize…", height=40)
        self.path_entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        ctk.CTkButton(pick, text="Browse Folder", width=145, height=40,
                      command=self.choose_folder).grid(row=0, column=1)

        actions = ctk.CTkFrame(self, fg_color="transparent")
        actions.grid(row=2, column=0, padx=20, pady=8, sticky="ew")
        ctk.CTkCheckBox(actions, text="Preview before execution (Dry Run)",
                        variable=self.dry_run, onvalue=True, offvalue=False).pack(side="left", padx=(0, 18))
        ctk.CTkButton(actions, text="Organize Now", command=self.organize,
                      height=38).pack(side="left", padx=5)
        self.undo_button = ctk.CTkButton(actions, text="Undo Last Operation",
                                         command=self.undo, height=38,
                                         fg_color="#555b66", hover_color="#414650",
                                         state="disabled")
        self.undo_button.pack(side="left", padx=5)

        status = ctk.CTkFrame(self, corner_radius=10)
        status.grid(row=3, column=0, padx=20, pady=8, sticky="ew")
        status.grid_columnconfigure(0, weight=1)
        self.status_label = ctk.CTkLabel(status, text="Ready · 0 files processed")
        self.status_label.grid(row=0, column=0, padx=12, pady=8, sticky="w")
        self.progress = ctk.CTkProgressBar(status, height=9)
        self.progress.grid(row=1, column=0, padx=12, pady=(0, 10), sticky="ew")
        self.progress.set(0)

        log_frame = ctk.CTkFrame(self, corner_radius=12)
        log_frame.grid(row=4, column=0, padx=20, pady=(8, 20), sticky="nsew")
        log_frame.grid_rowconfigure(1, weight=1)
        log_frame.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(log_frame, text="Activity Log",
                     font=ctk.CTkFont(size=15, weight="bold")).grid(
                         row=0, column=0, padx=12, pady=(10, 4), sticky="w")
        self.log_box = ctk.CTkTextbox(log_frame, wrap="word", font=("Consolas", 12))
        self.log_box.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")
        self.log("Choose a folder. Preview mode is enabled by default.")

    def log(self, message):
        self.log_box.insert("end", message + "\n")
        self.log_box.see("end")

    def choose_folder(self):
        selected = filedialog.askdirectory(title="Select folder to organize")
        if selected:
            self.folder.set(selected)
            self.log(f"Selected folder: {selected}")

    @staticmethod
    def destination_category(path):
        ext = path.suffix.lower()
        for category, extensions in CATEGORIES.items():
            if ext in extensions:
                return category
        return "Others"

    @staticmethod
    def unique_destination(directory, filename):
        candidate = directory / filename
        if not candidate.exists():
            return candidate
        original = Path(filename)
        stem, suffix = original.stem, original.suffix
        index = 1
        while True:
            candidate = directory / f"{stem}_{index}{suffix}"
            if not candidate.exists():
                return candidate
            index += 1

    def organize(self):
        root_text = self.folder.get().strip()
        if not root_text:
            messagebox.showwarning("Folder required", "Please choose a folder first.")
            return
        root = Path(root_text).expanduser()
        if not root.is_dir():
            messagebox.showerror("Invalid folder", "The selected path is not a valid folder.")
            return

        try:
            files = [p for p in root.iterdir() if p.is_file()]
        except OSError as exc:
            messagebox.showerror("Access error", str(exc))
            return

        if not files:
            self.log("No files found at the selected folder's top level.")
            self.status_label.configure(text="0 files to process")
            self.progress.set(1)
            return

        self.last_moves = []
        self.undo_button.configure(state="disabled")
        total = len(files)
        moved = 0
        errors = 0
        preview = self.dry_run.get()
        self.progress.set(0)
        self.log(f"\n{'PREVIEW' if preview else 'EXECUTION'} — {total} top-level file(s)")

        for index, source in enumerate(files, start=1):
            category = self.destination_category(source)
            target_dir = root / category
            try:
                # Resolve a unique name without overwriting an existing file.
                destination = self.unique_destination(target_dir, source.name)
                if preview:
                    self.log(f"[PREVIEW] {source.name}  →  {category}/{destination.name}")
                    moved += 1
                else:
                    target_dir.mkdir(exist_ok=True)
                    # Re-check after directory creation to reduce collision risk.
                    destination = self.unique_destination(target_dir, source.name)
                    shutil.move(str(source), str(destination))
                    self.last_moves.append((str(destination), str(source)))
                    self.log(f"[MOVED] {source.name}  →  {category}/{destination.name}")
                    moved += 1
            except (OSError, shutil.Error) as exc:
                errors += 1
                self.log(f"[ERROR] {source.name}: {exc}")
            self.progress.set(index / total)
            self.status_label.configure(text=f"{'Previewed' if preview else 'Organized'} {moved}/{total} · Errors: {errors}")
            self.update_idletasks()

        if not preview and self.last_moves:
            self.undo_button.configure(state="normal")
            self.log(f"Completed. {moved} file(s) moved. Undo is available until the next operation or app close.")
        elif preview:
            self.log("Preview complete — no files were changed.")
        else:
            self.log(f"Finished with {errors} error(s); no files were moved.")
        self.status_label.configure(text=f"{'Preview' if preview else 'Done'} · {moved} file(s) · {errors} error(s)")

    def undo(self):
        if not self.last_moves:
            return
        restored = 0
        errors = 0
        self.log("\nUNDO — restoring the last operation")
        # Reverse order is safer if a future extension adds dependent moves.
        for destination_text, original_text in reversed(self.last_moves):
            destination = Path(destination_text)
            original = Path(original_text)
            try:
                if not destination.exists():
                    self.log(f"[SKIP] Missing organized file: {destination}")
                    errors += 1
                    continue
                if original.exists():
                    self.log(f"[SKIP] Original path is occupied: {original}")
                    errors += 1
                    continue
                shutil.move(str(destination), str(original))
                restored += 1
                self.log(f"[RESTORED] {destination.name} → {original}")
            except (OSError, shutil.Error) as exc:
                errors += 1
                self.log(f"[ERROR] Could not restore {destination.name}: {exc}")

        self.last_moves = []
        self.undo_button.configure(state="disabled")
        self.status_label.configure(text=f"Undo · Restored {restored} · Errors: {errors}")
        self.log(f"Undo finished: {restored} restored, {errors} issue(s). Empty category folders are left in place.")

if __name__ == "__main__":
    app = OrganizerApp()
    app.mainloop()
