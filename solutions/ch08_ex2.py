"""Compare three requests at one instant.
Book: Chapter 8, section 8.3
Run: python solutions/ch08_ex2.py
"""
from typing import NamedTuple


class Edition(NamedTuple):
    desk: str
    day: str
    edition: int
    revision: int


if __name__ == "__main__":
    planned = Edition("desk-17", "2026-06-08", 1, 1)
    for manual in (planned, planned._replace(desk="desk-18"),
                   planned._replace(revision=2)):
        print(manual, "merge" if manual == planned else "separate")
