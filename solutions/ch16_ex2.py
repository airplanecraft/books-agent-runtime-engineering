"""Compare a receipt-lost trial with its revised successor.
Book: Chapter 16, section 16.3
Run: python solutions/ch16_ex2.py ABSOLUTE_BEFORE ABSOLUTE_AFTER
"""
import json
import sys
from pathlib import Path


def audit(before: Path, after: Path) -> bool:
    def read(folder: Path, name: str) -> object:
        return json.loads((folder / (name + ".json")).read_text())

    prior, current = read(before, "sender"), read(after, "sender")
    decisions = read(after, "report")
    old, new = prior[0]["current"], current[0]["current"]
    return (old["revision"] + 1 == new["revision"] and old["team"] == new["team"]
            and old["warehouse"] == new["warehouse"]
            and current[0]["receipt"] == old and current[0]["approval"] == old
            and current[0]["attempts"] == 0
            and decisions[0].get("action") == "hold"
            and decisions[0]["reason"] == "approval-mismatch"
            and read(before, "destination") == read(after, "destination")
            and read(after, "resources") == [])


if __name__ == "__main__":
    ok = audit(Path(sys.argv[1]), Path(sys.argv[2]))
    print("PASS revised snapshot" if ok else "REVIEW revised snapshot")
    raise SystemExit(int(not ok))
