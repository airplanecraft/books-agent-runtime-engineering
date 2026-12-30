"""Examine a disputed first delivery before approving a retry.
Book: Chapter 10, section 10.3
Run: python solutions/ch10_ex2.py
"""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch10"))
from store import TEXT, deliver, prepare, snapshot


def main() -> None:
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        prepare(folder)
        path = folder / "inbox.db"
        wrong = "Use the loading bay."
        results = [deliver(path, body) for body in (wrong, TEXT, TEXT)]
        rows = snapshot(path, "SELECT * FROM inbox")
        assert results == ["accepted", "conflict", "conflict"]
        assert len(rows) == 1 and rows[0]["body"] == wrong
        print(*results)
        print(rows[0]["body"])


if __name__ == "__main__":
    main()
