"""Deliver the fixed approved document in a child process.
Book: Chapter 5, section 5.1
Run: python run.py 05 demo
"""
import os
from pathlib import Path
import sqlite3
import sys

TASK = "brief-001"
BODY = "The east door opens at nine."


def deliver(folder: Path, stop: str) -> None:
    sender = sqlite3.connect(folder / "sender.db")
    inbox = sqlite3.connect(folder / "recipient.db")
    with sender:
        body, = sender.execute(
            "SELECT body FROM jobs WHERE task=?", (TASK,)
        ).fetchone()
        sender.execute("UPDATE jobs SET state='pending' WHERE task=?", (TASK,))
    # region: boundary
    if stop == "before":
        os._exit(71)
    with inbox:
        inbox.execute("INSERT INTO mail VALUES (?, ?)",
                      (TASK, body))
    if stop == "after":
        os._exit(72)
    # endregion
    with sender:
        sender.execute("UPDATE jobs SET state='done' WHERE task=?", (TASK,))
    sender.close()
    inbox.close()


if __name__ == "__main__":
    deliver(Path(sys.argv[1]), sys.argv[2])
