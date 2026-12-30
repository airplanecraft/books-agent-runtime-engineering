"""Run local revision and review cases.
Book: Chapter 7, section 7.1
Run: python run.py 07 demo
"""
import argparse
import json
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import mkdtemp

from store import approve, claim, initialize, revise, seed


def save(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n")


def trial(folder: Path, scenario: str) -> dict:
    folder.mkdir(exist_ok=True)
    path = folder / "sender.db"
    draft = seed()
    task = draft["task_id"]
    with closing(sqlite3.connect(path)) as sender, closing(sqlite3.connect(path)) as editor:
        initialize(sender)
        rev = revise(editor, draft)
        approve(editor, task, rev, "fixture reviewer")
        save(folder / "approval.json", {"task": task, "revision": rev, "snapshot": draft,
                                        "reviewer": "fixture reviewer"})
        seen, = sender.execute("SELECT rev FROM job WHERE task=? AND state='approved'",
                               (task,)).fetchone()
        early = scenario == "inflight"
        if early:
            early_count = claim(sender, task, seen)
            assert early_count == 1
        if scenario != "unchanged":
            draft["evidence"]["version"] = 2
            draft["text"] = draft["evidence"]["text"] = "Use the west entrance."
            current = revise(editor, draft)
            if scenario == "reapproved":
                approve(editor, task, current, "fixture reviewer")
        counts = [claim(sender, task, seen), claim(sender, task, seen)]
        current, state = sender.execute("SELECT rev,state FROM job").fetchone()
        starts = [r for r, in sender.execute("SELECT rev FROM starts ORDER BY rev")]
        events = []
        for started in starts:
            value, = sender.execute("SELECT snapshot FROM history WHERE task=? AND rev=?",
                                    (task, started)).fetchone()
            events.append({"event": "start", "revision": started, "snapshot": json.loads(value)})
        (folder / "events.jsonl").write_text("".join(json.dumps(e) + "\n" for e in events))
    return dict(read=seen, claims=counts, current=current, state=state, starts=starts)


def student_check() -> None:
    from copy import deepcopy
    from starter import bind_approval
    draft = seed()
    candidate = {"task": draft["task_id"], "revision": 1, "snapshot": draft}
    for label in ["equal", "task", "revision", "recipient_id", "text", "edition", "evidence"]:
        other = deepcopy(candidate)
        if label in {"task", "revision"}:
            other[label] = "changed"
        elif label == "evidence":
            other["snapshot"]["evidence"]["version"] = 9
        elif label != "equal":
            other["snapshot"][label] = "changed"
        review = dict(candidate, reviewer="Alex")
        if bind_approval(review, other) is not (label == "equal"):
            raise SystemExit(f"Review the {label} case in section 7.3.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["demo", "change", "check"])
    parser.add_argument("--student", action="store_true")
    args = parser.parse_args()
    root = Path("work/07")
    root.mkdir(parents=True, exist_ok=True)
    folder = Path(mkdtemp(prefix=args.mode + "-", dir=root)).resolve()
    cases = {"demo": ["unchanged"], "change": ["changed", "reapproved"],
             "check": ["unchanged", "changed", "reapproved", "inflight"]}[args.mode]
    report = {}
    for case in cases:
        row = trial(folder / case, case)
        expected = {"unchanged": ([1, 0], 1, "started", [1]),
                    "changed": ([0, 0], 2, "draft", []),
                    "reapproved": ([0, 0], 2, "approved", []),
                    "inflight": ([0, 0], 2, "draft", [1])}
        assert (row["claims"], row["current"], row["state"], row["starts"]) == expected[case]
        report[case] = row
        print(case, *row["claims"], row["current"], row["state"])
    save(folder / "report.json", report)
    if args.student:
        student_check()
        print("Seven binding cases passed")
    print(folder)


if __name__ == "__main__":
    main()
