"""Keep the sender and receiver in separate local databases.
Book: Chapter 14, section 14.1
Run: python run.py 14 demo
"""
import json
import sqlite3
from contextlib import closing
from pathlib import Path


def connect(path: Path) -> sqlite3.Connection:
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS items "
               "(k TEXT PRIMARY KEY, body TEXT NOT NULL)")
    return db


def create(path: Path, key: str, body: dict) -> bool:
    with closing(connect(path)) as db, db:
        # region: insert
        sql = ("INSERT INTO items VALUES (?, ?) "
               "ON CONFLICT(k) DO NOTHING")
        inserted = db.execute(sql, (key, json.dumps(body)))
        return inserted.rowcount == 1
        # endregion


def read(path: Path, key: str) -> dict | None:
    with closing(connect(path)) as db:
        row = db.execute("SELECT body FROM items WHERE k=?", (key,)).fetchone()
    return None if row is None else json.loads(row[0])


def finish(path: Path, key: str, before: dict) -> bool:
    after = dict(before, state="done")
    with closing(connect(path)) as db, db:
        result = db.execute("UPDATE items SET body=? WHERE k=? AND body=?",
                            (json.dumps(after), key, json.dumps(before)))
        return result.rowcount == 1
