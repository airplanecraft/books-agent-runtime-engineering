"""Compare delivery keys for two independently requested recipients.
Book: Chapter 6, section 6.1
Run: python solutions/ch06_ex1.py
"""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch06"))
from inbox import BODY, KEY, counts, deliver, setup


def main() -> None:
    with TemporaryDirectory() as folder:
        path = Path(folder) / "recipient.db"
        setup(path)
        team, _, slot, edition = KEY
        other = (team, "Morgan", slot, edition)
        for key in [KEY, other, other]:
            print(*deliver(path, key, BODY))
        print(*counts(path))


if __name__ == "__main__":
    main()
