"""Compare two isolated demo inboxes.
Book: Chapter 1, section 1.3
Run: python solutions/ch01_ex1.py
"""
import json
from pathlib import Path
import subprocess
import sys

first_file = None
for number in (1, 2):
    output = subprocess.check_output([sys.executable, "run.py", "01", "demo"], text=True)
    folder = Path(output.splitlines()[0])
    rows = json.loads((folder / "inbox.json").read_text(encoding="utf-8"))
    if number == 1:
        first_file = folder / "inbox.json"
        original = first_file.read_bytes()
    print(folder)
    print("Inbox", number, len(rows), rows[0]["receipt_id"])
print("First file unchanged", first_file.read_bytes() == original)
