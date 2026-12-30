"""Recover a partially cleaned inventory.
Book: Chapter 13, section 13.3
Run: python solutions/ch13_ex2.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch13"))
from plan import remaining


def main() -> None:
    inventory = {"session": "absent", "runtime": "lab-owned",
                 "zip-object": "lab-owned", "lab-logs": "borrowed"}
    print(", ".join(remaining(inventory)))
    print("Inspect until absent; preserve borrowed logs.")


if __name__ == "__main__":
    main()
