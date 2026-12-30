"""Apply the reader's policy to a durable snapshot.
Book: Chapter 16, section 16.2
Run: python run.py 16 demo
"""
import csv
from pathlib import Path
from types import ModuleType

from fixture import read, write


def key(row: dict) -> tuple:
    # region: identity
    return row["team"], row["warehouse"], row["revision"]
    # endregion


def run(folder: Path, policy: ModuleType) -> list[dict]:
    jobs = read(folder, "sender")
    rows = read(folder, "sources")
    destination = read(folder, "destination")
    decisions = []
    for job in jobs:
        current = job["current"]
        team, warehouse, revision = key(current)
        before = job["attempts"]
        selected = policy.select_source(rows, team, warehouse)
        contract = job["contract"]
        records = [r for r in destination if key(r) == key(current)]
        if selected != current:
            action, reason = "hold", "source-mismatch"
        elif not policy.approved(current, job["approval"]):
            action, reason = "hold", "approval-mismatch"
        else:
            visible = records if contract == "lookup" else []
            action, reason = policy.recover(contract, current, visible, job["receipt"])
            if action == "retry":
                job["attempts"] += 1
                if contract == "opaque" or not records:
                    destination.append(current)
        decisions.append(dict(team=team, warehouse=warehouse, revision=revision,
                              contract=contract, action=action, reason=reason,
                              attempts_before=before, attempts_after=job["attempts"]))
    write(folder, "destination", destination)
    write(folder, "sender", jobs)
    persist(folder, decisions)
    return decisions


def persist(folder: Path, decisions: list[dict]) -> None:
    write(folder, "report", decisions)
    with (folder / "decision-sheet.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, decisions[0].keys())
        writer.writeheader()
        writer.writerows(decisions)
