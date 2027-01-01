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
            self.
