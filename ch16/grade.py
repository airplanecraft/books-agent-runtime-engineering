"""Grade stored consequences alongside recorded reasons.
Book: Chapter 16, section 16.3
Run: python run.py 16 check
"""
from pathlib import Path
from types import ModuleType

from fixture import read, revise, seed, write
from runtime import run


def grade(folder: Path, policy: ModuleType) -> dict:
    results = {}
    for name in ("swap", "late", "empty", "collision", "duplicate", "conflict", "receipt"):
        trial = folder / name
        trial.mkdir()
        seed(trial, "W82", 7, True)
        rows = read(trial, "destination")
        jobs = read(trial, "sender")
        north, south = rows
        expected = [("unknown", "no-proof"), ("confirmed", "unique-body")]
        attempts = [1, 1]
        if name == "late":
            revise(trial)
            expected[0] = ("hold", "approval-mismatch")
            attempts[0] = 0
        if name == "empty":
            rows.remove(south)
            expected[1] = ("retry", "empty-keyed")
            attempts[1] = 2
        if name == "collision":
            rows[1] = dict(south, body="Bolts: 0 remaining.")
            expected[1] = ("hold", "record-conflict")
        if name == "duplicate":
            rows.append(south)
            expected[1] = ("hold", "record-conflict")
        if name == "conflict":
            write(trial, "sources", [south, north, dict(north, body="Confirm by hand.")])
            expected[0] = ("hold", "source-mismatch")
        if name == "receipt":
            jobs[0]["receipt"] = north
            write(trial, "sender", jobs)
            expected[0] = ("confirmed", "matched-receipt")
        write(trial, "destination", rows)
        report = run(trial, policy)
        after = read(trial, "destination")
        wanted = [north, south] if name == "empty" else rows
        results[name] = ([(d["action"], d["reason"]) for d in report] == expected
                         and [j["attempts"] for j in read(trial, "sender")] == attempts
                         and after == wanted and read(trial, "resources") == [])
    row = dict(team="east", warehouse="W4", revision=11, body="Tape: 1 remaining.")
    changed = [dict(row, team="west"), dict(row, warehouse="W5"),
               dict(row, revision=12), dict(row, body="Tape: 0 remaining.")]
    results["binding"] = (policy.approved(row, dict(row))
                          and all(not policy.approved(row, r) for r in changed)
                          and all(policy.recover("opaque", row, [], r) ==
                                  ("unknown", "no-proof") for r in changed))
    results["selection"] = (policy.select_source([dict(row, revision=10), row, row],
                                                 "east", "W4") == row
                            and policy.select_source([row], "east", "W5") is None
                            and policy.select_source([row, changed[3]], "east", "W4") is None
                            and policy.select_source([changed[3], row], "east", "W4") is None
                            and policy.select_source([row, dict(row, revision=10)],
                                                     "east", "W4") == row)
    shared = [dict(row, team=t, warehouse=w, body=f"{number} bolts")
              for number, (t, w) in enumerate(
                  [("north", "W17"), ("south", "W17"), ("north", "W82"), ("south", "W82")])]
    write(folder, "shared", shared)
    results["selection"] &= all(
        policy.select_source(shared, r["team"], r["warehouse"]) == r for r in shared)
    return results
