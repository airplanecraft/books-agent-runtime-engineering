"""Inspect the old start before deciding about a correction.
Book: Chapter 7, section 7.3
Run: python solutions/ch07_ex2.py
"""
import json
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    output = subprocess.check_output([sys.executable, "run.py", "07", "check"], text=True)
    folder = Path(output.splitlines()[-1])
    rows = json.loads((folder / "report.json").read_text())
    for case in ("changed", "inflight"):
        print(case, rows[case]["starts"], "query recipient" if rows[case]["starts"]
              else "review current draft")
