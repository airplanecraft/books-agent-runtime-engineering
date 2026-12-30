"""Count only the requested recipient's rows when the list is complete.
Book: Chapter 1, section 1.3
Run: python solutions/ch01_ex2.py
"""


def count_for(rows: list | None, recipient: str) -> int | str:
    if rows is None:
        return "unknown"
    count = 0
    for row in rows:
        if row["recipient_id"] == recipient:
            count += 1
    return count


if __name__ == "__main__":
    inbox = [{"recipient_id": "desk-18"}, {"recipient_id": "desk-17"},
             {"recipient_id": "desk-18"}]
    for evidence in [inbox, [], None]:
        print(count_for(evidence, "desk-18"))
