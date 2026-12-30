"""Check the result of repeated late cancellation.
Book: Chapter 9, section 9.3
Run: python solutions/ch09_ex2.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch09"))
from main import apply, submit


def solve() -> None:
    folder, _ = submit()
    for action in ("release", "cancel", "cancel"):
        result = apply(folder, action)
        print(result["state"], result["receipts"], result["followups"])


if __name__ == "__main__":
    solve()
