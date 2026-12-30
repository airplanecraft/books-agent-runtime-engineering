"""Reproduce the two supplied handoff sheets for the fixed W17 exercise.
Book: Chapter 16, section 16.1
Run: python run.py 16 demo
"""
from pathlib import Path

from fixture import read
from runtime import persist


def example(folder: Path, changed: bool) -> list[dict]:
    jobs = read(folder, "sender")
    observations = [("hold", "approval-mismatch") if changed else ("confirmed", "unique-body"),
                    ("unknown", "no-proof")]
    decisions = []
    for job, (action, reason) in zip(jobs, observations):
        row = job["current"]
        decisions.append(dict(team=row["team"], warehouse=row["warehouse"],
                              revision=row["revision"], contract=job["contract"],
                              action=action, reason=reason, attempts_before=job["attempts"],
                              attempts_after=job["attempts"]))
    persist(folder, decisions)
    return decisions
