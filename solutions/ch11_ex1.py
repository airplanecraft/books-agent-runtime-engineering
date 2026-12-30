"""Check a task held by only one team.
Book: Chapter 11, section 11.3
Run: python solutions/ch11_ex1.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch11"))
from policy import Context, call, seed


def main() -> None:
    rows = seed()
    rows["south", "desk-23"] = rows.pop(("south", "desk-17"))
    request = dict(action="read", task="desk-23")
    for who in ("Sam", "Lee"):
        event = call(rows, Context(who), request)
        print(who, event["status"], event.get("text", ""))


if __name__ == "__main__":
    main()
