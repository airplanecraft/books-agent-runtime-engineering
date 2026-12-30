"""Read the two local editions of the approved hours notice.
Book: Chapter 3, section 3.2
Run: python run.py 03 change
"""

def notice(version: int, start: str, text: str) -> dict:
    return dict(source_id="notice-8", recipient_id="desk-17", version=version,
                start=start, end="2026-07-01", text=text)


NOTICES = [
    notice(1, "2026-06-01", "The east door opens at nine."),
    notice(2, "2026-06-15", "The east door opens at ten."),
]


def covers(row: dict, day: str) -> bool:
    # region: dates
    start, end = row["start"], row["end"]
    return start <= day < end
    # endregion


def select_source(rows: list[dict], source_id: str, recipient_id: str,
                  day: str) -> dict | None:
    # region: select
    eligible = [row for row in rows if row["source_id"] == source_id
                and row["recipient_id"] == recipient_id
                and covers(row, day)]
    if not eligible:
        return None
    latest = max(row["version"] for row in eligible)
    winners = [row for row in eligible if row["version"] == latest]
    if any(row != winners[0] for row in winners):
        return None
    return winners[0]
    # endregion
