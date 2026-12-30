"""Run the checkpoint experiment in a fresh local directory.
Book: Chapter 4, section 4.1
Run: python run.py 04 demo
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from selection import selected
from storage import deliver, store, trial


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("demo", "change", "check"))
    parser.add_argument("--from", dest="source", type=Path)
    args = parser.parse_args()
    if args.source and args.mode != "demo":
        parser.error("--from requires demo")
    try:
        draft = selected(args.source)
    except (OSError, ValueError) as error:
        parser.exit(1, f"STOP. {error}\n")
    base = Path.cwd() / "work/04"
    base.mkdir(exist_ok=True, parents=True)
    folder = Path(tempfile.mkdtemp(prefix=args.mode + "-", dir=base))
    store(folder, draft)
    deliver(folder, draft)
    report = {}
    if args.mode == "change":
        inside, outside = trial(folder, draft["task_id"], "Trial wording.")
        print("Writer sees:", inside)
        print("Other reader sees:", outside)
        report.update(writer=inside, other_reader=outside)
    reader = Path(__file__).with_name("reader.py")
    data = json.loads(subprocess.check_output(
        [sys.executable, reader, folder, draft["task_id"]], text=True))
    print("Restored:", data["draft"]["text"])
    print("Inbox rows:", len(data["receipts"]))
    if data["draft"] != draft or data["receipts"] != [[draft["recipient_id"], draft["text"]]]:
        raise ValueError("Restored records differ from the selected draft.")
    if args.mode == "check":
        key = [draft[k] for k in ("recipient_id", "business_date", "edition")]
        report["attempts"] = [dict(key=key, session=s, attempt=a)
                              for s, a in [("s1", "a1"), ("s2", "a2")]]
        for attempt in report["attempts"]:
            print(*attempt["key"], attempt["session"], attempt["attempt"])
        print("Receipt owner: inbox.db")
    report.update(data)
    (folder / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(folder)


if __name__ == "__main__":
    main()
