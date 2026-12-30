"""Run a fixed-clock edition without sending a notice.
Book: Chapter 8, section 8.1
Run: python run.py 08 demo
"""
import argparse
import json
import tempfile
from pathlib import Path

from cases import CASES, END
from policy import after
from starter import retry_decision
from timing import DAY, arrival

TASK = {"desk": "desk-17", "recipient": "Lee",
        "business_date": DAY[:-1], "edition": 1,
        "source": "notice-8", "version": 1,
        "text": "The east door opens at nine."}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("demo", "change", "check"))
    parser.add_argument("--arrived", default=DAY + "17:00+08:00")
    args = parser.parse_args()
    report: dict = {"task": TASK, "slot": DAY + "09:00Z", "deadline": END}
    status = 0
    if args.mode == "demo":
        try:
            action = arrival(args.arrived)
        except ValueError as exc:
            parser.error(str(exc))
        report.update(arrived=args.arrived, decision=action)
        print(args.arrived, action)
    elif args.mode == "change":
        events = []
        for label, clock, attempt, error, evidence, _ in CASES:
            decision = after(DAY + clock, END, attempt, error, evidence)
            events.append(dict(label=label, now=DAY + clock, attempt=attempt,
                               error=error, evidence=evidence, decision=decision))
            print(label, decision)
        report["events"] = events
    else:
        checks = {}
        for label, clock, attempt, error, evidence, expected in CASES:
            try:
                result = retry_decision(DAY + clock, END, attempt, error, evidence)
            except NotImplementedError:
                print("OPEN: implement retry_decision in ch08/starter.py")
                break
            checks[label] = result == expected
            print("PASS" if checks[label] else "FAIL", label)
        report["checks"] = checks
        status = int(False in checks.values())
    parent = Path("work/08").resolve()
    parent.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix=args.mode + "-", dir=parent))
    (folder / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(folder)
    return status


if __name__ == "__main__":
    raise SystemExit(main())
