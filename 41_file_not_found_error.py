from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "missing.txt"
    try:
        path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Error: requested file was not found.")
        path.write_text("practice file", encoding="utf-8")
    print("Fix:", path.read_text(encoding="utf-8"))

