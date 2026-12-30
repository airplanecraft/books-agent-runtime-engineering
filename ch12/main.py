"""Run the local trace and budget exercises.
Book: Chapter 12, section 12.1
Run: python run.py 12 demo
"""
import argparse
import json
import tempfile
from pathlib import Path

from gate import ITEMS, grade
from ledger import experiment


def save(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["demo", "change", "check"])
    parser.add_argument("--answers", type=Path)
    args = parser.parse_args()
    base = Path("work/12").resolve()
    base.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(dir=base, prefix=args.mode + "-"))
    if args.mode == "check":
        save(folder / "questions.json",
             [dict(evidence=q, choices=c) for q, c, _, _ in ITEMS])
        save(folder / "answers.json", [None] * len(ITEMS))
        report = (grade(json.loads(args.answers.read_text(encoding="utf-8")))
                  if args.answers else dict(status="OPEN"))
        print(report["status"], *report.get("review", []))
    else:
        scenarios = ([("normal", 20, 1)] if args.mode == "demo" else
                     [("tight", 13, 1), ("unknown", 20, None)])
        report = {}
        for name, limit, rate in scenarios:
            events, summary = experiment(limit, rate)
            report[name] = summary
            with (folder / (name + ".jsonl")).open("w", encoding="utf-8") as f:
                for event in events:
                    print(json.dumps(event), file=f)
            print(name, summary["model_calls"], summary["requests"],
                  summary["deliveries"], summary["available"], summary["stop"])
    save(folder / "report.json", report)
    print(folder)


if __name__ == "__main__":
    main()
