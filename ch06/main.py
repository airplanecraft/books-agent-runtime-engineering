"""Recover an intentionally lost reply using the recipient's contract.
Book: Chapter 6, section 6.3
Run: python run.py 06 check
"""
import argparse
import json
from pathlib import Path
import sqlite3
from tempfile import mkdtemp

from inbox import BODY, KEY, counts, deliver, setup


def save(path: Path, name: str, data: object) -> None:
    (path / name).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def run(path: Path, variant: str, age: int, window: int) -> dict:
    sink = path / "recipient.db"
    sender = path / "sender.db"
    setup(sink)
    save(path, "case.json", dict(task="desk-17", key=KEY, body=BODY,
                                source="notice-8", version=1))
    with sqlite3.connect(sender) as db:
        db.execute("CREATE TABLE job(state TEXT, receipt INTEGER)")
        db.execute("INSERT INTO job VALUES ('pending',NULL)")
    if variant == "opaque":
        # This destination accepts copies and exposes no receipt lookup.
        with sqlite3.connect(sink) as db:
            db.executescript("CREATE TABLE copies(body TEXT);")
            db.execute("INSERT INTO copies VALUES (?)", (BODY,))
            db.execute("INSERT INTO requests VALUES (?)", (json.dumps(KEY),))
    else:
        deliver(sink, KEY, BODY)  # Deliberately discard the first response.
    receipt = None
    if variant == "opaque":
        result = "hold_unqueryable"
    elif age >= window:
        result = "hold_expired"
    else:
        body = BODY if variant == "same" else "The west door opens at nine."
        result, receipt = deliver(sink, KEY, body)
    if receipt is not None:
        with sqlite3.connect(sender) as db:
            db.execute("UPDATE job SET state='confirmed', receipt=?", (receipt,))
        save(path, "receipt.json", dict(key=KEY, receipt=receipt))
    with sqlite3.connect(sender) as db:
        state = db.execute("SELECT state FROM job").fetchone()[0]
    requests, rows = counts(sink)
    if variant == "opaque":
        with sqlite3.connect(sink) as db:
            rows = db.execute("SELECT count(*) FROM copies").fetchone()[0]
    return dict(result=result, receipt=receipt, requests=requests, rows=rows,
                sender=state, age=age, window=window)


def main() -> None:
    cli = argparse.ArgumentParser()
    cli.add_argument("command", choices=["demo", "change", "check"])
    cli.add_argument("--age", type=int, default=1)
    cli.add_argument("--window", type=int, default=10)
    args = cli.parse_args()
    if args.age < 0 or args.window < 0:
        cli.error("ages and windows must be nonnegative minutes")
    root = Path("work/06")
    root.mkdir(parents=True, exist_ok=True)
    path = Path(mkdtemp(dir=root)).resolve()
    cases = [("same", args.age), ("changed", args.age),
             ("expired", args.window), ("opaque", args.age)]
    selected = cases if args.command == "check" else [cases[args.command == "change"]]
    reports = {}
    for variant, age in selected:
        folder = path if len(selected) == 1 else path / variant
        folder.mkdir(exist_ok=True)
        record = run(folder, variant, age, args.window)
        reports[variant] = record
        print(variant, record["result"], record["requests"], record["rows"], record["sender"])
    save(path, "report.json", reports)
    print(path)


if __name__ == "__main__":
    main()
