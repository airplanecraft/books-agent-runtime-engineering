"""Count distinct pickup requests within one library.
Book: Chapter 2, section 2.3
Run: python solutions/ch02_ex2.py
"""


def count_requests(rows: list[tuple]) -> int:
    unique = set()
    for card, day, book, attempt in rows:
        if not card:
            raise ValueError("Missing card")
        unique.add((card, day, book))
    return len(unique)


requests = [("c7", "Monday", "b1", "a1"), ("c7", "Monday", "b1", "a2"),
            ("c8", "Monday", "b1", "a3")]
assert count_requests(requests) == 2
print(count_requests(requests))
try:
    count_requests([("", "Monday", "b1", "a4")])
except ValueError as error:
    print(error)
else:
    raise AssertionError("Accepted a missing card")
