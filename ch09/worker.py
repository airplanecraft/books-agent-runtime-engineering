"""Wait independently for release, cancellation, or expiry.
Book: Chapter 9, section 9.2
Run: python run.py 09 change
"""
import sys
import time
from pathlib import Path
from state import TEXT, connect, mark


def work(folder: Path) -> None:
    stop = time.monotonic() + 900
    while True:
        with connect(folder) as db:
            db.execute("BEGIN IMMEDIATE")
            state, gate, clock = db.execute("SELECT * FROM job").fetchone()
            if state not in ("queued", "waiting"):
                return
            if clock >= "09:10Z":
                mark(db, "expired")
                return
            if time.monotonic() >= stop:
                mark(db, "idle-stop")
                return
            if gate == "release":
                db.execute("INSERT INTO receiver VALUES (?)", (TEXT,))
                mark(db, "accepted")
                return
            if state == "queued":
                mark(db, "waiting")
        time.sleep(0.1)


if __name__ == "__main__":
    work(Path(sys.argv[1]))
