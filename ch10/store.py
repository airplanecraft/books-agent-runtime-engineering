"""Keep the job and the receiving desk in separate databases.
Book: Chapter 10, section 10.1
Run: python run.py 10 demo
"""
import sqlite3
from pathlib import Path

KEY = ("2026-06-08T09:00Z", "desk-17")
TEXT = "The east door opens at nine."


def prepare(folder: Path) -> None:
    with sqlite3.connect(folder / "jobs.db") as db:
        db.execute("""CREATE TABLE job (
            slot TEXT, desk TEXT, state TEXT, gen INTEGER,
            owner TEXT, until_tick INTEGER, PRIMARY KEY(slot, desk))""")
        db.execute("INSERT INTO job VALUES (?,?, 'queued',0,'',0)", KEY)
    with sqlite3.connect(folder / "inbox.db") as db:
        db.execute("""CREATE TABLE inbox (slot TEXT, desk TEXT,
            body TEXT, PRIMARY KEY(slot, desk))""")


def claim(path: Path, owner: str, expected: int, tick: int) -> int:
    with sqlite3.connect(path) as db:
        # region: takeover
        sql = """UPDATE job
            SET owner=?, gen=gen+1, until_tick=?,
                state='running'
            WHERE slot=? AND desk=? AND gen=?
            AND (state='queued' OR
                (state='running' AND until_tick<=?))"""
        args = (owner, tick + 5, *KEY, expected, tick)
        return db.execute(sql, args).rowcount
        # endregion


def finish(path: Path, owner: str, gen: int, tick: int) -> int:
    with sqlite3.connect(path) as db:
        return db.execute("""UPDATE job SET state='done'
            WHERE slot=? AND desk=? AND state='running'
            AND owner=? AND gen=? AND until_tick>?""",
            (*KEY, owner, gen, tick)).rowcount


def deliver(path: Path, body: str) -> str:
    with sqlite3.connect(path) as db:
        count = db.execute("INSERT INTO inbox VALUES (?,?,?) "
                           "ON CONFLICT(slot,desk) DO NOTHING",
                           (*KEY, body)).rowcount
        stored = db.execute("SELECT body FROM inbox WHERE slot=? AND desk=?",
                            KEY).fetchone()[0]
        if count:
            return "accepted"
        return "replay" if stored == body else "conflict"


def snapshot(path: Path, sql: str) -> list:
    with sqlite3.connect(path) as db:
        db.row_factory = sqlite3.Row
        return [dict(row) for row in db.execute(sql)]
