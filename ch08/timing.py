"""Evaluate a single approved UTC delivery window.
Book: Chapter 8, section 8.1
Run: python run.py 08 demo
"""
from datetime import datetime, timedelta, timezone

DAY = "2026-06-08T"


def stamp(value: str) -> datetime:
    moment = datetime.fromisoformat(value)
    if moment.utcoffset() is None:
        raise ValueError("include Z or a numeric offset")
    return moment.astimezone(timezone.utc)


SLOT = stamp(DAY + "09:00Z")
DEADLINE = SLOT + timedelta(minutes=10)


def arrival(value: str, revision: int = 1,
            canceled: bool = False,
            started: bool = False) -> str:
    now = stamp(value)
    if started:
        return "reconcile"
    if canceled:
        return "cancel"
    # region: window
    if now < SLOT:
        return "wait"
    if now >= DEADLINE:
        return "expired"
    # endregion
    return "eligible" if revision == 1 else "review"
