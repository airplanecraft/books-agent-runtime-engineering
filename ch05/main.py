"""Observe a crash from a surviving parent.
Book: Chapter 5, section 5.1
Run: python run.py 05 demo
"""
import argparse
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

from worker import BODY, TASK

WORKER = Path(__file__).resolve().with_name("worker.py")


def launch(folder: Path, point: str) -> int:
    child = subprocess.run(
        [sys.executable, str(WORKER), str(folder), point], timeout=10
    )
    return child.returncode


def observe(folder: Path) -> dict:
    with sqlite3.connect(folder / "sender.db") as sender:
        state, = sender.execute("SELECT state FROM jobs WHERE task=?", (TASK,)).fetchone()
    with sqlite3.connect(folder / "recipient.db") as inbox:
        copies, = inbox.execute("SELECT count(*) FROM mail WHERE task=?", (TASK,)).fetchone()
    return {"sender": state, "copies": copies}


def history(folder: Path, point: str) -> dict:
    folder.mkdir()
    with sqlite3.connect(folder / "sender.db") as sender:
        sender.execute("CREATE TABLE jobs(task TEXT PRIMARY KEY, body TEXT, state TEXT)")
        sender.execute("INSERT INTO jobs VALUES (?, ?, 'ready')", (TASK, BODY))
    with sqlite3.connect(folder / "recipient.db") as inbox:
        inbox.execute("CREATE TABLE mail(task TEXT, body TEXT)")
    status = launch(folder, point)
    if status != {"before": 71, "after": 72}[point]:
        raise RuntimeError(f"unexpected worker exit {status}")
    first = observe(folder)
    second_status = launch(folder, "none")
    if second_status:
        raise RuntimeError(f"retry exited {second_status}")
    second = observe(folder)
    print(f"{point} exit={status} {first['sender']} copies={first['copies']}")
    print(f"blind retry {second['sender']} copies={second['copies']}")
    return {"exit_code": status, "first": first, "retry_exit": second_status, "retry": second}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["demo", "change", "check"])
    args = parser.parse_args()
    base = Path("work/05")
    base.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix=args.action + "-", dir=base)).resolve()
    points = {"demo": ["before"], "change": ["after"], "check": ["before", "after"]}
    report = {"task": TASK, "recipient": "desk-17", "name": "Lee", "date": "2026-06-08",
              "edition": 1, "source": "notice-8 v1", "body": BODY, "histories": {}}
    for point in points[args.action]:
        report["histories"][point] = history(folder / point, point)
    if args.action == "check":
        first, second = report["histories"].values()
        assert first["first"] == {"sender": "pending", "copies": 0}
        assert second["first"] == {"sender": "pending", "copies": 1}
        assert first["retry"]["copies"] == 1 and second["retry"]["copies"] == 2
    (folder / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")
    print(folder)


if __name__ == "__main__":
    main()
