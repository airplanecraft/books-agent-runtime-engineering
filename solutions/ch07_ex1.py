"""Compare a review with the candidate to be sent.
Book: Chapter 7, section 7.3
Run: python solutions/ch07_ex1.py
"""


def bind_approval(review: dict, candidate: dict) -> bool:
    fields = ("task", "revision", "snapshot")
    return all(review[field] == candidate[field] for field in fields)


if __name__ == "__main__":
    item = dict(task="desk-copy", revision=4, snapshot={"recipient_id": "desk-41",
                                                       "evidence": {"end": "2026-07-01"}})
    assert bind_approval(dict(item, reviewer="Morgan"), item.copy())
    changed = dict(item, snapshot=dict(item["snapshot"], evidence={"end": "2026-06-14"}))
    assert not bind_approval(item, changed)
    assert not bind_approval(item, dict(item, revision=5))
