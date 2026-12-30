"""Prepare two independent sender and receiver records.
Book: Chapter 16, section 16.2
Run: python run.py 16 change
"""
import json
from pathlib import Path


def read(folder: Path, name: str) -> object:
    return json.loads((folder / (name + ".json")).read_text())


def write(folder: Path, name: str, value: object) -> None:
    (folder / (name + ".json")).write_text(json.dumps(value, indent=2) + "\n")


def seed(folder: Path, warehouse: str, revision: int, swap: bool) -> None:
    samples = read(Path(__file__).parent / "starter", "sources")
    rows = [dict(r, warehouse=warehouse, revision=revision) for r in samples]
    contracts = ["opaque", "lookup"] if swap else ["lookup", "opaque"]
    jobs = [dict(current=row, approval=row, contract=c, attempts=1, receipt=None)
            for row, c in zip(rows, contracts)]
    write(folder, "sources", rows)
    write(folder, "sender", jobs)
    write(folder, "destination", rows)
    write(folder, "resources", [])


def revise(folder: Path) -> None:
    jobs = read(folder, "sender")
    rows = read(folder, "sources")
    old = jobs[0]["current"]
    changed = dict(old, revision=old["revision"] + 1, body="Bolts: 2 remaining.")
    rows.append(changed)
    jobs[0].update(current=changed, receipt=old, attempts=0)
    write(folder, "sources", rows)
    write(folder, "sender", jobs)
