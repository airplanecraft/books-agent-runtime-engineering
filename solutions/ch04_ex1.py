"""Retrieve another task by its bound lookup key.
Book: Chapter 4, section 4.3
Run: python solutions/ch04_ex1.py
"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch04"))
from selection import selected
from storage import restore, store


def main() -> None:
    with tempfile.TemporaryDirectory() as scratch:
        folder = Path(scratch)
        draft = dict(selected(None), task_id="Lee's rehearsal")
        store(folder, draft)
        try:
            restore(folder, "brief-001")
        except ValueError as error:
            print(error)
        print(restore(folder, draft["task_id"])["text"])


if __name__ == "__main__":
    main()
