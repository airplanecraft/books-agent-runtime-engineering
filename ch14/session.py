"""Run one session against committed sender and receiver records.
Book: Chapter 14, section 14.2
Run: python run.py 14 change
"""
import json
import sys
from pathlib import Path

from store import create, finish, read

KEY = "desk-17/2026-06-08/1"
NOTICE = dict(recipient="desk-17", name="Lee", day="2026-06-08",
              edition=1, source="notice-8", version=1,
              text="The east door opens at nine.")


def session(root: Path, who: str, scenario: str) -> dict:
    tasks = root / "tasks.sqlite"
    inbox = root / "inbox.sqlite"
    if who == "A":
        create(tasks, KEY, dict(state="pending", expected=NOTICE))
        delivered = dict(NOTICE)
        if scenario == "conflict":
            delivered["version"] = 2
        if not create(inbox, KEY, delivered):
            raise ValueError("session A requires a fresh case")
        return dict(session=who, task="pending", receiver="committed",
                    receipt="dropped by adapter")
    task = read(tasks, KEY)
    if task is None or task["state"] != "pending":
        raise ValueError("expected a pending task")
    if scenario == "opaque":
        return dict(session=who, task="pending", result="pause for review",
                    calls=0)
    expected = task["expected"]
    inserted = create(inbox, KEY, expected)
    actual = read(inbox, KEY)
    if actual != expected:
        return dict(session=who, task="pending", result="content conflict",
                    inserted=inserted, actual=actual)
    updated = finish(tasks, KEY, task)
    return dict(session=who, task=read(tasks, KEY)["state"],
                result="matched", inserted=inserted, updated=updated)


if __name__ == "__main__":
    print(json.dumps(session(Path(sys.argv[1]), sys.argv[2], sys.argv[3])))
