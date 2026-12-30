"""Grade a reader's selection with new dates, scopes and ties.
Book: Chapter 3, section 3.3
Run: python run.py 03 check
"""
from collections.abc import Callable, Iterator

from notices import NOTICES


def grade(select: Callable) -> Iterator[tuple[str, bool]]:
    old, new = NOTICES
    cases = [
        ("before change", [new, old], "2026-06-14", old),
        ("opening day", [old, new], "2026-06-15", new),
        ("closing day", [old, new], "2026-07-01", None),
        ("other desk", [dict(new, recipient_id="desk-18"), old], "2026-06-20", old),
        ("other notice", [dict(new, source_id="parking"), old], "2026-06-20", old),
        ("disagreement", [new, dict(new, text="Closed today."), old], "2026-06-20", None),
        ("repeat copy", [new, dict(new)], "2026-06-20", new),
    ]
    for label, rows, day, expected in cases:
        result = select(rows, "notice-8", "desk-17", day)
        yield label, result == expected
