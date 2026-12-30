"""Authorize local task reads and notes.
Book: Chapter 11, section 11.2
Run: python run.py 11 demo
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Context:
    principal: str


GRANTS = {
    "Lee": ("north", frozenset({"read", "note"})),
    "Sam": ("south", frozenset({"read"})),
}


def seed() -> dict:
    rows = {}
    for team, door in (("north", "east"), ("south", "west")):
        rows[team, "desk-17"] = dict(
            source="notice-8", edition=1, date="2026-06-08", time="09:00Z",
            text=f"The {door} door opens at nine.", notes=[])
    return rows


def call(rows: dict, context: Context, request: dict) -> dict:
    principal = context.principal
    action, task = request["action"], request["task"]
    claimed = request.get("team")
    event = dict(principal=principal, action=action, task=task, claimed=claimed)
    if principal not in GRANTS:
        return dict(event, status="unknown principal")
    # region: authorize
    tenant, allowed = GRANTS[principal]
    event["tenant"] = tenant
    if claimed is not None and claimed != tenant:
        return dict(event, status="team mismatch")
    if action not in allowed:
        return dict(event, status="action denied")
    row = rows.get((tenant, task))
    # endregion
    if row is None:
        return dict(event, status="missing task")
    if action == "note":
        row["notes"].append(request["text"])
        return dict(event, status="saved")
    return dict(event, status="read", text=row["text"])
