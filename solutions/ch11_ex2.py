"""Check a written note under a shared task number.
Book: Chapter 11, section 11.3
Run: python solutions/ch11_ex2.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch11"))
from policy import Context, call, seed


def main() -> None:
    rows = seed()
    request = dict(action="note", task="desk-17", text="hinge inspected")
    for who in ("Sam", "Lee"):
        print(who, call(rows, Context(who), request)["status"])
        for team in ("north", "south"):
            print(team, rows[team, "desk-17"]["notes"])


if __name__ == "__main__":
    main()
