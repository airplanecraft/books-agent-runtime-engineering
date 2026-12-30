"""Save a sender checkpoint and a recipient record in separate files.
Book: Chapter 4, section 4.2
Run: python run.py 04 demo
"""
import json
import sqlite3
from contextlib import closing
from pathlib import Path


def store(folder: Path, draft: dict) -> None:
    with closing(sqlite3.connect(folder / "sender.db")) as db:
        db.execute("CREATE TABLE drafts (task TEXT PRIMARY KEY, snapshot TEXT)")
        key = draft["task_id"]
        snapshot = json.dumps(draft)
        # region: save
        db.execute("INSERT INTO drafts VALUES (?, ?)",
                   (key, snapshot))
        db.commit()
        # endregion


def deliver(folder: Path, draft: dict) -> None:
    with closing(sqlite3.connect(folder / "inbox.db")) as db:
        db.execute("CREATE TABLE receipts (recipient TEXT, body TEXT)")
        db.execute("INSERT INTO receipts VALUES (?, ?)",
                   (draft["recipient_id"], draft["text"]))
        db.commit()


def restore(folder: Path, key: str) -> dict:
    with closing(sqlite3.connect(folder / "sender.db")) as db:
        # region: query
        row = db.execute(
            "SELECT snapshot FROM drafts WHERE task = ?",
            (key,),
        ).fetchone()
        if row is None:
            raise ValueError("No saved draft for this task.")
        return json.loads(row[0])
        # endregion


def receipts(folder: Path) -> list:
    with closing(sqlite3.connect(folder / "inbox.db")) as db:
        return db.execute("SELECT recipient, body FROM receipts").fetchall()


def trial(folder: Path, key: str, replacement: str) -> tuple[str, str]:
    with closing(sqlite3.connect(folder / "sender.db")) as db:
        changed = restore(folder, key)
        changed["text"] = replacement
        db.execute("UPDATE drafts SET snapshot = ? WHERE task = ?",
                   (json.dumps(changed), key))
        own = db.execute("SELECT snapshot FROM drafts WHERE task = ?", (key,)).fetchone()
        inside = json.loads(own[0])["text"]
        outside = restore(folder, key)["text"]
        db.rollback()
    return inside, outside
