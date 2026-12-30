"""Write one local event for the coordinator.
Book: Chapter 2, section 2.1
Run: python ch02/main.py demo
"""
import json
import os
from pathlib import Path
import sys


def record(folder: Path, session: str) -> None:
    events = folder / "events.jsonl"
    if events.exists():
        previous = json.loads(events.read_text(encoding="utf-8"))
        attempt = "a2"
    else:
        previous = json.loads((folder / "previous.json").read_text(encoding="utf-8"))
        attempt = previous["attempt_id"]
    row = dict(task_id=previous["task_id"], session_id=session, attempt_id=attempt,
               recipient_id=previous["recipient_id"], business_date=previous["business_date"],
               edition=previous["edition"], pid=os.getpid())
    with events.open("a", encoding="utf-8") as output:
        print(json.dumps(row), file=output)


if __name__ == "__main__":
    record(Path(sys.argv[1]), sys.argv[2])
