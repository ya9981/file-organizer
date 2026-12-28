# File Organizer

A dark-mode desktop GUI built with **CustomTkinter** to sort top-level files in a folder into category subfolders safely, with dry-run preview and single-operation undo.

## Features

- Categorizes top-level files into `Images`, `Videos`, `Audio`, `Documents`, `Archives`, `Programs`, `Code`, or `Others` (subfolders are not traversed).
- Preview mode (**Dry Run**) enabled by default.
- Automatic filename conflict resolution (`_1`, `_2`, ...).
- **Undo Last Operation** to restore moved files before starting another run or closing the app.

## Installation & Usage

### Option 1: Windows Executable (Recommended)
Download `organizer.exe` from the [Releases](https://github.com/ya9981/file-organizer/releases) page and run it directly without installing Python.

### Option 2: Run from Source (Python)
```bash
git clone [https://github.com/ya9981/file-organizer.git](https://github.com/ya9981/file-organizer.git)
cd file-organizer
pip install -r requirements.txt
python organizer.py
