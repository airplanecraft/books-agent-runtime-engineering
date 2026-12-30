"""Reference decision for a missed or failed attempt.
Book: Chapter 8, section 8.3
Run: python run.py 08 check (after copying this file to ch08/starter.py)
"""
from datetime import timedelta
from timing import stamp


def retry_decision(now: str, deadline: str, attempt: int,
                   error: str, evidence: str) -> str:
    if attempt < 1:
        raise ValueError("attempts start at one")
    current, end = stamp(now), stamp(deadline)
    if evidence == "receipt":
        return "done"
    if evidence != "absent":
        return "reconcile"
    if error != "temporary":
        return "stop"
    if attempt >= 3:
        return "limit"
    delay = 2 * attempt
    if current + timedelta(seconds=delay) >= end:
        return "expired"
    return f"retry in {delay}s"
