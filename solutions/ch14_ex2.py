"""Decide from a late lookup after the retention window.
Book: Chapter 14, section 14.3
Run: python solutions/ch14_ex2.py
"""
def decide(expected: dict, actual: dict | None) -> str:
    if actual is None:
        return "pause: delivery may have expired"
    if expected != actual:
        return "review conflict"
    return "close"


if __name__ == "__main__":
    expected = dict(version=3)
    for row in (expected, dict(version=4), None):
        print(decide(expected, row))
