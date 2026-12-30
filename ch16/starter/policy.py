"""Implement the warehouse team's delivery policy.
Book: Chapter 16, section 16.1
Run: python run.py 16 check --policy PATH
"""


def select_source(rows: list[dict], team: str, warehouse: str) -> dict | None:
    raise NotImplementedError


def approved(current: dict, approval: dict) -> bool:
    raise NotImplementedError


def recover(contract: str, current: dict, matches: list[dict],
            receipt: dict | None) -> tuple[str, str]:
    raise NotImplementedError
