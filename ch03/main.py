"""Make a local evidence-bound draft.
Book: Chapter 3, section 3.1
Run: python run.py 03 demo
"""
import argparse
import json
import tempfile
from pathlib import Path

from challenge import grade
from handoff import SEED, load
from loop import run


def save(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def experiment(folder: Path, case: dict, scenario: str) -> None:
    folder.mkdir(exist_ok=True)
    result, events, draft = run(case, scenario)
    save(folder / "input.json", dict(case, source_id="notice-8"))
    save(folder / "report.json", dict(result=result, steps=len(events), limit=2))
    (folder / "events.jsonl").write_text("".join(json.dumps(e) + "\n" for e in events), encoding="utf-8")
    for event in events:
        p = event["proposal"]
        print(event["step"], p["action"], p["source_id"], end="")
        if "tool_result" in event:
            print(" -> v" + str(event["tool_result"]["version"]), end="")
        print()
    print(result)
    if draft:
        save(folder / "draft.json", draft)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("demo", "change", "check"))
    parser.add_argument("--from", dest="source", type=Path)
    args = parser.parse_args()
    if args.source and args.mode != "demo":
        parser.error("--from requires demo")
    try:
        case = load(args.source)
    except (OSError, ValueError, RuntimeError):
        parser.exit(1, "STOP. Use the full original 02 demo folder or run 03 demo alone.\n")
    base = Path.cwd() / "work/03"
    base.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix=args.mode + "-", dir=base))
    print("Local fixture")
    if args.mode == "demo":
        print("Source", args.source or SEED)
        experiment(folder, case, "normal")
    elif args.mode == "change":
        for name, day, scenario in [("opening", "2026-06-15", "normal"),
                                    ("missing", case["business_date"], "missing"),
                                    ("repeat", case["business_date"], "repeat")]:
            print(name, day)
            experiment(folder / name, dict(case, business_date=day), scenario)
    else:
        try:
            import starter
            print("Starter", Path(starter.__file__).resolve())
            results = dict(grade(starter.select_source))
        except NotImplementedError:
            print("OPEN: implement select_source in ch03/starter.py")
            results = {}
        save(folder / "report.json", results)
        for label, passed in results.items():
            print("PASS" if passed else "REVIEW", label)
        if results and not all(results.values()):
            parser.exit(1, f"Review section 3.3. Results in {folder}\n")
    print(folder)


if __name__ == "__main__":
    main()
