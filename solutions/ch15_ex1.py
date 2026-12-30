"""Decide which clock prevents a queued start in a delayed run.
Book: Chapter 15, section 15.2
Run: python solutions/ch15_ex1.py
"""


def decision(delivery_age: int, queue_age: int) -> str:
    if delivery_age >= 120:
        return "scheduler expired"
    if queue_age >= 120:
        return "queue expired"
    if delivery_age + queue_age >= 180:
        return "business deadline"
    return "eligible"


if __name__ == "__main__":
    for pair in [(119, 60), (119, 61), (119, 120), (120, 0)]:
        print(*pair, decision(*pair))
