"""Persist one job and its local receiving desk.
Book: Chapter 9, section 9.1
Run: python run.py 09 demo
"""
import json
import sqlite3
import tempfile
import uuid
from pathlib import Path

TEXT = "The east door opens at nine."


def create() -> tuple[Path, str]:
    root = Path("work/09").resolve()
    root.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(dir=root))
    job = uuid.uuid4().hex
    manifest = dict(job=job, desk="desk-17", recipient="Lee",
                    day="2026-06-08", edition=1, source="notice-8 v1",
                    slot="09:00Z", deadline="09:10Z", text=TEXT)
    (folder / "manifest.json").write_text(json.dumps(manifest))
    with sqlite3.connect(folder / "job.db") as db:
        db.executescript("""
            CREATE TABLE job(state TEXT, gate TEXT, clock TEXT);
            INSERT INTO job VALUES ('queued','hold','09:00Z');
            CREATE TABLE receiver(body TEXT);
            CREATE TABLE followup(reason TEXT);
            CREATE TABLE events(state TEXT);
            INSERT INTO events VALUES ('queued');
        """)
    return folder, job


def connect(folder: Path) -> sqlite3.Connection:
    return sqlite3.connect((folder / "job.db").as_uri() + "?mode=rw", uri=True)


def validate(folder: Path, job: str) -> None:
    if not folder.is_absolute():
        raise ValueError("resume requires an absolute folder")
    manifest = json.loads((folder / "manifest.json").read_text())
    if manifest["job"] != job or not (folder / "job.db").is_file():
        raise ValueError("job and folder must match")


def report(folder: Path) -> dict:
    with connect(folder) as db:
        db.execute("BEGIN")
        state, gate, clock = db.execute("SELECT * FROM job").fetchone()
        facts = dict(state=state, gate=gate, clock=clock,
                     receipts=db.execute("SELECT count(*) FROM receiver").fetchone()[0],
                     followups=db.execute("SELECT count(*) FROM followup").fetchone()[0],
                     events=[r[0] for r in db.execute("SELECT state FROM events ORDER BY rowid")])
    return facts


def mark(db: sqlite3.Connection, state: str) -> None:
    db.execute("UPDATE job SET state=?", (state,))
    db.execute("INSERT INTO events VALUES (?)", (state,))


def cancel(folder: Path) -> None:
    with connect(folder) as db:
        db.execute("BEGIN IMMEDIATE")
        state, = db.execute("SELECT state FROM job").fetchone()
        # region: cancel
        if state in ("queued", "waiting"):
            mark(db, "canceled")
        elif state == "accepted":
            db.execute("INSERT INTO followup VALUES (?)",
                       ("Ask Lee about a correction",))
            mark(db, "reconcile")
        # endregion
