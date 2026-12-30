"""Persist reservations, runtime starts and recipient evidence locally.
Book: Chapter 15, section 15.1
Run: python run.py 15 demo
"""
import json
import sqlite3
from pathlib import Path

MINUTE = "2026-06-08T09:00Z"
TEXT = "The east door opens at nine."


class Desk:
    def __init__(self, folder: Path) -> None:
        self.db = sqlite3.connect(folder / "desk.db")
        self.inbox = sqlite3.connect(folder / "inbox.db")
        self.db.executescript("""
            create table jobs (id integer primary key, key text unique);
            create table starts (id integer primary key);
            create table gate (enabled integer);
            insert into gate values (1);
        """)
        self.inbox.execute("create table receipts (id integer primary key, body text)")
        self.events: list[dict] = []

    def record(self, stage: str, **fields: object) -> None:
        self.events.append(dict(stage=stage, **fields))

    def admit(self, recipient: str, age: int, scheduled: str, crash: bool = False) -> int | None:
        key = json.dumps(["north", recipient, scheduled, 1])
        with self.db:
            self.db.execute("begin immediate")
            enabled = self.db.execute("select enabled from gate").fetchone()[0]
            if not enabled or age >= 180:
                self.record("disabled" if not enabled else "deadline", age=age)
                return None
            row = self.db.execute("select id from jobs where key=?", (key,)).fetchone()
            if row:
                self.record("lookup", job=row[0])
                return row[0]
            cursor = self.db.execute("insert into jobs(key) values (?)", (key,))
            job = int(cursor.lastrowid)
        self.record("reserved", job=job)
        if crash:
            raise RuntimeError("interrupted before start")
        self.start(job, age)
        return job

    def start(self, job: int, age: int) -> None:
        # A serialized local stand-in for a token-aware runtime start.
        with self.db:
            self.db.execute("begin immediate")
            enabled = self.db.execute("select enabled from gate").fetchone()[0]
            if enabled and age < 180:
                inserted = self.db.execute("insert or ignore into starts values (?)", (job,))
                if inserted.rowcount:
                    self.record("start", job=job)

    def poll(self, job: int, age: int) -> str:
        started = self.db.execute("select id from starts where id=?", (job,)).fetchone()
        if not started:
            return "reserved"
        if self.inbox.execute("select id from receipts where id=?", (job,)).fetchone():
            return "received"
        if age >= 180:
            return "expired"
        return "running"

    def finish(self, job: int, age: int) -> None:
        enabled = self.db.execute("select enabled from gate").fetchone()[0]
        if enabled and self.poll(job, age) == "running":
            with self.inbox:
                self.inbox.execute("insert or ignore into receipts values (?,?)", (job, TEXT))
            self.record("receipt", job=job)

    def disable(self) -> None:
        with self.db:
            self.db.execute("update gate set enabled=0")
        self.record("gate_closed")
