"""Find the smallest two-attempt allowance.
Book: Chapter 12, section 12.3
Run: python solutions/ch12_ex1.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch12"))
from ledger import experiment


def main() -> None:
    for cap in (31, 32):
        _, report = experiment(cap, 2)
        print(cap, report["model_calls"], report["spent"], report["stop"])


if __name__ == "__main__":
    main()
