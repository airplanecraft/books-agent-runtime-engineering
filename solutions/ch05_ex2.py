"""Compare final sender states with receiver counts.
Book: Chapter 5, section 5.3
Run: python solutions/ch05_ex2.py PATH_TO_CHECK_REPORT
"""
import json
from pathlib import Path
import sys


def compare(path: Path) -> None:
    histories = json.loads(path.read_text())["histories"]
    for point in ("before", "after"):
        first = histories[point]["first"]
        final = histories[point]["retry"]
        print(point, final["sender"], first["copies"], final["copies"])


if __name__ == "__main__":
    compare(Path(sys.argv[1]))
