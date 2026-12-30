"""Compare a quoted zero price with a missing quote.
Book: Chapter 12, section 12.3
Run: python solutions/ch12_ex2.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch12"))
from ledger import experiment


def main() -> None:
    for price in (0, None):
        _, report = experiment(0, price)
        print(price, report["model_calls"], report["available"], report["stop"])


if __name__ == "__main__":
    main()
