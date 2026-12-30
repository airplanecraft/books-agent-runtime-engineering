"""Deliver a fixed brief to a local test inbox.
Book: Chapter 1, section 1.2
Run: python ch01/main.py demo
"""
import argparse
import json
from pathlib import Path
import tempfile

ROOT = Path.cwd() / "work" / "01"
SEED = Path(__file__).with_name("seed") / "case.json"
BASE = dict(recipient_id="desk-17", display_name="Lee", business_date="2026-06-08", edition=1)
MARKER = {"schema": 1, "mode": "change"}


def save(path: Path, value: object) -> None:
    with path.open("x", encoding="utf-8") as target:
        print(json.dumps(value, indent=2), file=target)


def load(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def fresh(mode: str) -> Path:
    ROOT.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(dir=ROOT, prefix=mode + "-"))
    print(folder)
    return folder


def deliver(folder: Path, case: dict) -> None:
    request = dict(case, source_id="notice-8")
    draft = dict(request, text="The east door opens at nine.")
    save(folder / "input.json", request)
    save(folder / "draft.json", draft)
    # region: accept
    inbox = folder / "inbox.json"
    row = dict(draft, receipt_id="r1")
    save(inbox, [row])
    rows = load(inbox)
    count = len(rows)
    # endregion
    save(folder / "receipt.json", {"receipt_id": "r1", **case})
    save(folder / "report.json", dict(case, schema=1, task_id="brief-001",
                                      session_id="s1", attempt_id="a1", deliveries=count))
    (folder / "events.jsonl").write_text(json.dumps({"accepted": "r1"}) + "\n", encoding="utf-8")
    print("Local fixture")
    print("Recipient", case["recipient_id"], case["display_name"])
    print("Inbox rows", count)
    print("Receipt", rows[0]["receipt_id"])


def resume(folder: Path) -> None:
    if (not folder.is_absolute() or folder.resolve() != folder or folder.parent != ROOT
            or not folder.name.startswith("change-") or not folder.is_dir()):
        raise ValueError("Use the full folder path printed by change.")
    print(folder)
    if any(file.is_symlink() for file in folder.iterdir()):
        raise ValueError("Use a fresh copy made by change.")
    marker = load(folder / "manifest.json")
    if marker != MARKER or type(marker["schema"]) is not int:
        raise ValueError("Wrong copy or version. Run change again.")
    print(folder / "case.json")
    case = load(folder / "case.json")
    if case != dict(BASE, recipient_id="desk-18") or type(case["edition"]) is not int:
        raise ValueError("Change only recipient_id to desk-18 in this copy.")
    if (folder / "input.json").exists():
        raise ValueError("Already used. Start a new copy with change.")
    deliver(folder, case)


def check(answers: list[str]) -> None:
    folder = fresh("check")
    evidence = ["A  no receipt, inbox unavailable",
                "B  two drafts, complete inbox [r7]",
                "C  one draft, complete inbox [r8, r9]"]
    print(*evidence, sep="\n")
    print("Give counts in order. Choose zero, one, two or unknown.")
    passed = answers == ["unknown", "one", "two"]
    save(folder / "report.json", dict(schema=1, evidence=evidence, answers=answers, passed=passed if answers else None))
    (folder / "events.jsonl").write_text(json.dumps({"answered": bool(answers)}) + "\n", encoding="utf-8")
    if answers:
        if not passed:
            raise ValueError("Recheck which inboxes you can inspect and count their rows.")
        print("3/3")


def main() -> None:
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("mode", choices=["demo", "change", "check"])
    parser.add_argument("answers", nargs="*")
    parser.add_argument("--resume", type=Path)
    arguments = parser.parse_args()
    if arguments.resume and arguments.mode != "change":
        parser.error("Only change accepts --resume.")
    if arguments.answers and arguments.mode != "check":
        parser.error("Only check accepts answers.")
    try:
        if arguments.mode == "check":
            return check(arguments.answers)
        if arguments.resume:
            return resume(arguments.resume)
        case = load(SEED)
        if case != BASE or type(case["edition"]) is not int:
            raise ValueError("Restore the original seed/case.json.")
        folder = fresh(arguments.mode)
        save(folder / "case.json", case)
        if arguments.mode == "demo":
            deliver(folder, case)
        else:
            save(folder / "manifest.json", MARKER)
            print(folder / "case.json")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
