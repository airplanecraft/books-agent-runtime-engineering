"""Exercise receiver keys across two editions.
Book: Chapter 14, section 14.3
Run: python solutions/ch14_ex1.py
"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch14"))
from store import create, read


def main() -> None:
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "inbox.sqlite"
        prefix = "desk-21/2026-06-10/"
        for key, value in [(1, 1), (2, 2), (1, 3)]:
            print(create(path, prefix + str(key), dict(edition=value)))
        for key in (1, 2):
            print(read(path, prefix + str(key)))


if __name__ == "__main__":
    main()
