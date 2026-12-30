"""Commit an edition and its receipt together.
Book: Chapter 6, section 6.2
Run: python run.py 06 demo
"""
import json
import sqlite3
from pathlib import Path

Key = tuple[str, str, str, int]
KEY: Key = ("north", "Lee", "2026-06-08T09:00Z", 1)
BODY = "The east door opens at nine."


def setup(path: Path) -> None:
    with sqlite3.connect(path) as db:
        db.executescript("""
        CREATE TABLE inbox(receipt INTEGER PRIMARY KEY, k TEXT UNIQUE,
                           body TEXT NOT NULL);
        CREATE TABLE requests(k TEXT);
        """)


def deliver(path: Path, key: Key, body: str) -> tuple[str, int | None]:
    encoded = json.dumps(key)
    with sqlite3.connect(path) as db:
        db.execute("INSERT INTO requests VALUES (?)", (encoded,))
        fresh = db.execute(
            "INSERT INTO inbox(k,body) VALUES (?,?) "
            "ON CONFLICT(k) DO NOTHING", (encoded, body)
        ).rowcount
        receipt, stored = db.execute(
            "SELECT receipt,body FROM inbox WHERE k=?", (encoded,)
        ).fetchone()
        # region: compare
        if stored != body:
            return "conflict", None
        if fresh:
            return "accepted", receipt
        return "replay", receipt
        # endregion


def counts(path: Path) -> tuple[int, int]:
    with sqlite3.connect(path) as db:
        return (db.execute("SELECT count(*) FROM requests").fetchone()[0],
                db.execute("SELECT count(*) FROM inbox").fetchone()[0])
