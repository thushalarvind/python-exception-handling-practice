from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    file_path = Path(folder) / "notes.txt"
    file_path.touch()
    try:
        file_path.mkdir()
    except FileExistsError:
        print("Error: a file already uses that path.")
    folder_path = Path(folder) / "notes-folder"
    folder_path.mkdir(exist_ok=True)
    print("Fix: directory ready =", folder_path.is_dir())

