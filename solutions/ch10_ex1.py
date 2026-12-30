"""Test ownership transfer at the second expiry.
Book: Chapter 10, section 10.3
Run: python solutions/ch10_ex1.py
"""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch10"))
from store import claim, finish, prepare


def main() -> None:
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        prepare(folder)
        path = folder / "jobs.db"
        assert claim(path, "A", 0, 0) == claim(path, "B", 1, 5) == 1
        results = [claim(path, "C", 2, t) for t in (9, 10)]
        results += [finish(path, "B", 2, 11), finish(path, "C", 3, 11)]
        assert results == [0, 1, 0, 1]
        print(*results)


if __name__ == "__main__":
    main()
