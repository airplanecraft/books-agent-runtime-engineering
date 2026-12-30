"""Test the last covered minute and the first uncovered minute.
Book: Chapter 6, section 6.3
Run: python solutions/ch06_ex2.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    for age in (3, 4):
        result = subprocess.run(
            [sys.executable, str(ROOT / "ch06/main.py"), "demo",
             "--window", "4", "--age", str(age)],
            capture_output=True, text=True, check=True)
        print(age, result.stdout.splitlines()[0])


if __name__ == "__main__":
    main()
