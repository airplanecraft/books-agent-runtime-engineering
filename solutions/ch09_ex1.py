"""Inspect deadline handling at the exact cutoff.
Book: Chapter 9, section 9.3
Run: python solutions/ch09_ex1.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch09"))
from main import apply, submit


def solve() -> None:
    folder, _ = submit()
    for action in ("expire", "release"):
        result = apply(folder, action)
        print(result["clock"], result["state"], result["receipts"])


if __name__ == "__main__":
    solve()
