"""Choose a next action after an attempted delivery.
Book: Chapter 8, section 8.2
Run: python run.py 08 change
"""
from datetime import timedelta
from timing import stamp


def after(now: str, deadline: str, attempt: int,
          error: str, evidence: str) -> str:
    current, end = stamp(now), stamp(deadline)
    if attempt < 1:
        raise ValueError("attempts start at one")
    if evidence == "receipt":
        return "done"
    if evidence != "absent":
        return "reconcile"
    if error != "temporary":
        return "stop"
    # region: delay
    delays = (2, 4)
    if attempt > len(delays):
        return "limit"
    seconds = delays[attempt - 1]
    if current + timedelta(seconds=seconds) >= end:
        return "expired"
    return f"retry in {seconds}s"
    # endregion
