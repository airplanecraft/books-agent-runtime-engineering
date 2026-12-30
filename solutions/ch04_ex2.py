"""Observe a trial edit from two separate connections.
Book: Chapter 4, section 4.3
Run: python solutions/ch04_ex2.py
"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch04"))
from selection import selected
from storage import restore, store, trial


def main() -> None:
    with tempfile.TemporaryDirectory() as scratch:
        folder = Path(scratch)
        draft = selected(None)
        store(folder, draft)
        inside, outside = trial(folder, draft["task_id"], "Use the south entrance.")
        print("Writer:", inside)
        print("During edit, other reader:", outside)
        print("After rollback:", restore(folder, draft["task_id"])["text"])


if __name__ == "__main__":
    main()
