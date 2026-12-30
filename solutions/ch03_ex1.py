"""Select the highest eligible, unambiguous notice.
Book: Chapter 3, section 3.3
Run: python solutions/ch03_ex1.py
"""
import sys
from pathlib import Path


def select_source(rows: list[dict], source_id: str, recipient_id: str,
                  day: str) -> dict | None:
    valid = []
    for row in rows:
        if row["source_id"] == source_id and row["recipient_id"] == recipient_id:
            if row["start"] <= day < row["end"]:
                valid.append(row)
    if not valid:
        return None
    latest = max(row["version"] for row in valid)
    top = [row for row in valid if row["version"] == latest]
    if any(row != top[0] for row in top):
        return None
    return top[0]


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch03"))
    from challenge import grade
    for label, passed in grade(select_source):
        print("PASS" if passed else "REVIEW", label)
