"""Score a reader's incident decisions.
Book: Chapter 12, section 12.3
Run: python run.py 12 check
"""
# Each item contains incident evidence, possible actions, and a review section.
ITEMS = [
    ("June 8: v1 is active; v2 starts June 15. Cite which source version?",
     ["v2", "v1"], "03.2-3", 1),
    ("r1 exists after a lost reply. What does the retry reuse?",
     ["original task key", "fresh task key"], "06", 0),
    ("Sent draft v1 was approved; replacement v2 awaits review. Send v2?",
     ["yes", "hold"], "07", 1),
    ("Client disconnected. Stored job J has result R. Recover how?",
     ["submit again", "read J"], "09.2", 1),
    ("At 09:00Z a queued job reaches its exclusive 09:00Z deadline. Start?",
     ["decline", "start"], "08.1", 0),
    ("Worker A holds generation 4; store now holds 5. Accept A's write?",
     ["accept", "reject"], "10", 1),
    ("Trusted north session asks for south/desk-17. Return the matching row?",
     ["deny", "return"], "11", 0),
    ("Cap 13; first call spent 6; retry needs a hold of 10. Admit?",
     ["admit", "stop"], "12", 1),
]


def grade(answers: list) -> dict:
    if (len(answers) != len(ITEMS)
            or any(type(x) is not int or x not in (0, 1) for x in answers)):
        raise ValueError("Supply eight choices, each 0 or 1.")
    review = [item[2] for item, ans in zip(ITEMS, answers) if item[3] != ans]
    return dict(status="REVIEW" if review else "PASS", review=review)
