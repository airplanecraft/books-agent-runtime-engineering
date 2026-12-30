"""Cases for deciding what to do after an attempt.
Book: Chapter 8, section 8.3
Run: python run.py 08 check
"""
from timing import DAY

END = DAY + "09:10Z"
CASES = (
    ("first", "09:01Z", 1, "temporary", "absent", "retry in 2s"),
    ("second", "09:02Z", 2, "temporary", "absent", "retry in 4s"),
    ("cap", "09:03Z", 3, "temporary", "absent", "limit"),
    ("boundary", "09:09:58Z", 1, "temporary", "absent", "expired"),
    ("missed", "17:12+08:00", 1, "temporary", "absent", "expired"),
    ("permanent", "09:01Z", 1, "permanent", "absent", "stop"),
    ("uncertain", "09:12Z", 2, "permanent", "unknown", "reconcile"),
    ("received", "09:12Z", 3, "temporary", "receipt", "done"),
)
