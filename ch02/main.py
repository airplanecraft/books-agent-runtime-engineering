"""Compare two attempts without delivering a brief.
Book: Chapter 2, section 2.1
Run: python ch02/main.py demo
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path.cwd() / "work"
SEED = Path(__file__).with_name("seed")
CASE = dict(recipient_id="desk-17", display_name="Lee", business_date="2026-06-08", edition=1)
REPORT = dict(CASE, schema=1, task_id="brief-001", session_id="s1", attempt_id="a1", deliveries=1)


def load(source: Path, name: str, expected: dict) -> dict:
    path = source / name
    if path.is_symlink() or not path.is_file():
        raise ValueError
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    # Compare JSON types too. Python considers True equal to 1.
    if json.dumps(data, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError
    return data


def save(folder: Path, name: str, data: dict) -> None:
    (folder / name).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def fresh(mode: str) -> Path:
    base = ROOT / "02"
    base.mkdir(parents=True, exist_ok=True)
    return Path(tempfile.mkdtemp(dir=base, prefix=mode + "-"))


def compare(mode: str, source: Path | None) -> None:
    if source is not None:
        if (source.parent != ROOT / "01" or source.resolve() != source
                or not source.name.startswith("demo-")):
            raise ValueError
    case = load(source or SEED, "case.json", CASE)
    report = load(source or SEED, "report.json", REPORT)
    folder = fresh(mode)
    save(folder, "case.json", case)
    save(folder, "previous.json", report)
    print("Local fixture")
    print("task session attempt")
    # region: workers
    script = Path(__file__).with_name("worker.py")
    second_session = "s2" if mode == "demo" else "s1"
    for session in ["s1", second_session]:
        command = [
            sys.executable, str(script), str(folder), session
        ]
        subprocess.run(command, check=True)
    # endregion
    events = (folder / "events.jsonl").read_text(encoding="utf-8")
    attempts = [json.loads(line) for line in events.splitlines()]
    save(folder, "report.json", dict(schema=1, mode=mode, attempts=attempts))
    for row in attempts:
        print(row["task_id"], row["session_id"], row["attempt_id"])
    print("Source", (source or SEED).resolve())
    print(folder)


def check(answer: str | None) -> None:
    folder = fresh("check")
    rows = ["A Lee desk-39 2026-06-11 1 s7 a7",
            "B Lee desk-40 2026-06-11 1 s7 a8",
            "C Lee desk-39 2026-06-11 1 s8 a9",
            "D Lee ?       2026-06-11 1 s8 a10"]
    print("Local fixture")
    print("  who desk    day        ed s  try")
    print(*rows, sep="\n")
    print("Group in first-seen order. Example AB,C,?")
    result = "OPEN" if answer is None else "PASS" if answer == "AC,B,?" else "REVIEW"
    save(folder, "case.json", {"rows": rows})
    save(folder, "report.json", dict(schema=1, mode="check", result=result))
    (folder / "events.jsonl").write_text(json.dumps({"result": result}) + "\n", encoding="utf-8")
    print(result)
    print(folder)
    if result == "REVIEW":
        sys.exit("REVIEW the groups, their order and missing fields.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["demo", "change", "check"])
    parser.add_argument("--from", dest="source", type=Path)
    parser.add_argument("--answer")
    args = parser.parse_args()
    if args.source and args.mode != "demo" or args.answer is not None and args.mode != "check":
        parser.error("Use --from with demo or --answer with check.")
    try:
        if args.mode == "check":
            check(args.answer)
        else:
            compare(args.mode, args.source)
    except (OSError, ValueError, RuntimeError):
        sys.exit("STOP. Check the original 01 demo folder and write access. Try 02 demo alone.")
