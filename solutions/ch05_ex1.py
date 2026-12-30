"""Choose a recovery action for one stopped sender.
Book: Chapter 5, section 5.3
Run: python solutions/ch05_ex1.py
"""


def decide(count: int | None) -> str:
    if count is None:
        return "hold: inbox unavailable"
    if count < 0:
        raise ValueError("invalid count")
    if count == 0:
        return "send: inbox empty"
    if count == 1:
        return "confirm: matching slip"
    return "review: duplicate slips"


if __name__ == "__main__":
    for observation in (None, 0, 1, 3, -1):
        try:
            print(observation, decide(observation))
        except ValueError as error:
            print(observation, error)
