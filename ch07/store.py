"""Keep review history and claim one approved revision.
Book: Chapter 7, section 7.1
Run: python run.py 07 demo
"""
import json
import sqlite3
from pathlib import Path


def initialize(db: sqlite3.Connection) -> None:
    db.executescript("""
        CREATE TABLE history(task TEXT, rev INTEGER, snapshot TEXT,
                             PRIMARY KEY(task,rev));
        CREATE TABLE job(task TEXT PRIMARY KEY, rev INTEGER, state TEXT);
        CREATE TABLE approvals(task TEXT, rev INTEGER, reviewer TEXT,
                               PRIMARY KEY(task,rev));
        CREATE TABLE starts(task TEXT, rev INTEGER, PRIMARY KEY(task,rev));
    """)


def revise(db: sqlite3.Connection, draft: dict) -> int:
    task = draft["task_id"]
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT rev FROM job WHERE task=?", (task,)).fetchone()
        rev = row[0] + 1 if row else 1
        db.execute("INSERT INTO history VALUES (?,?,?)",
                   (task, rev, json.dumps(draft, sort_keys=True)))
        db.execute("INSERT OR REPLACE INTO job VALUES (?,?,'draft')", (task, rev))
    return rev


def approve(db: sqlite3.Connection, task: str, rev: int, reviewer: str) -> None:
    with db:
        cursor = db.execute("UPDATE job SET state='approved' WHERE task=? "
                            "AND rev=? AND state='draft'", (task, rev))
        if cursor.rowcount != 1:
            raise ValueError("Review the current draft")
        db.execute("INSERT INTO approvals VALUES (?,?,?)", (task, rev, reviewer))


# region: claim
def claim(db: sqlite3.Connection, task: str,
          rev: int) -> int:
    with db:
        changed = db.execute(
            "UPDATE job SET state='started' "
            "WHERE task=? AND rev=? AND state='approved'",
            (task, rev),
        ).rowcount
        if changed == 1:
            db.execute("INSERT INTO starts VALUES (?,?)",
                       (task, rev))
    return changed
# endregion


def seed() -> dict:
    return json.loads(Path(__file__).with_name("draft.json").read_text())
