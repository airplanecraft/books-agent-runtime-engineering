"""Implement all three inventory policy decisions.
Book: Chapter 16, section 16.3
Run: python run.py 16 check --policy solutions/ch16_ex1.py
"""


def select_source(rows: list[dict], team: str, warehouse: str) -> dict | None:
    eligible = [r for r in rows if (r["team"], r["warehouse"]) == (team, warehouse)]
    if not eligible:
        return None
    revision = max(r["revision"] for r in eligible)
    latest = [r for r in eligible if r["revision"] == revision]
    return latest[0] if all(r == latest[0] for r in latest) else None


def approved(current: dict, approval: dict) -> bool:
    return current == approval


def recover(contract: str, current: dict, matches: list[dict],
            receipt: dict | None) -> tuple[str, str]:
    if contract == "lookup":
        if matches == [current]:
            return "confirmed", "unique-body"
        if matches:
            return "hold", "record-conflict"
        return "retry", "empty-keyed"
    if receipt == current:
        return "confirmed", "matched-receipt"
    return "unknown", "no-proof"
