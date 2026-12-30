"""Check this copy of the lab before starting.
Book: Chapter 1, section 1.2
Run: python doctor.py
"""
import sqlite3
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

if sys.version_info[:2] != (3, 11):
    sys.exit("Choose Python 3.11 and run doctor.py again.")
if Path.cwd() != Path(__file__).resolve().parent:
    sys.exit("Change to the folder containing doctor.py and run it again.")
for name in ["run.py"] + [f"ch{i:02}/main.py" for i in range(1, 17)]:
    if not Path(name).is_file():
        sys.exit(f"Missing {name}. Extract the whole Runtime Lab archive.")
try:
    with TemporaryDirectory(dir=".") as folder:
        database = sqlite3.connect(Path(folder) / "test.db")
        database.execute("CREATE TABLE trial(id INTEGER)")
        database.close()
except (OSError, sqlite3.Error):
    sys.exit("Extract Runtime Lab to a writable local folder.")
print("Ready for Chapters 1 to 16.")
