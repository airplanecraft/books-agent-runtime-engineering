"""Submit, inspect and control an independent local worker.
Book: Chapter 9, section 9.1
Run: python run.py 09 demo
"""
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from state import cancel, connect, create, report, validate


def wait(folder: Path, states: set[str]) -> dict:
    until = time.monotonic() + 8
    while time.monotonic() < until:
        facts = report(folder)
        if facts["state"] in states:
            return facts
        time.sleep(0.05)
    raise ValueError("worker did not reach expected state")


def submit() -> tuple[Path, str]:
    folder, job = create()
    worker = Path(__file__).resolve().with_name("worker.py")
    flags = (dict(creationflags=subprocess.DETACHED_PROCESS) if os.name == "nt"
             else dict(start_new_session=True))
    subprocess.Popen([sys.executable, str(worker), str(folder)],
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, **flags)
    wait(folder, {"waiting"})
    return folder, job


def apply(folder: Path, action: str) -> dict:
    if action == "cancel":
        cancel(folder)
    elif action in ("release", "expire"):
        with connect(folder) as db:
            if action == "expire":
                db.execute("UPDATE job SET clock='09:10Z' WHERE state='waiting'")
            else:
                db.execute("UPDATE job SET gate='release' WHERE state='waiting'")
        wait(folder, {"accepted", "expired", "canceled", "reconcile", "idle-stop"})
    return report(folder)


def save(folder: Path, data: dict) -> None:
    (folder / "report.json").write_text(json.dumps(data, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["demo", "change", "check"])
    parser.add_argument("--resume", type=Path)
    parser.add_argument("--job")
    parser.add_argument("--action", choices=["poll", "cancel", "release", "expire"])
    args = parser.parse_args()
    if bool(args.resume) != bool(args.job):
        parser.error("supply both --resume and --job")
    if args.resume and args.mode != "change":
        parser.error("resume with change")
    if args.action and args.mode != "change":
        parser.error("use --action with change")
    if args.resume:
        folder, job = args.resume, args.job
        validate(folder, job)
    else:
        folder, job = submit()
    command = f'python run.py 09 change --resume "{folder}" --job {job}'
    if args.mode == "demo":
        print("waiting", job)
        print(command)
        facts = report(folder)
    elif args.mode == "change":
        print("poll", report(folder)["state"])
        facts = apply(folder, args.action or "release")
        print(facts["state"], facts["receipts"], facts["followups"])
    else:
        peer, peer_job = submit()
        validate(folder, job)
        validate(peer, peer_job)
        early = apply(folder, "cancel")
        untouched = report(peer)
        accepted = apply(peer, "release")
        late = apply(peer, "cancel")
        assert (early["state"], early["receipts"]) == ("canceled", 0)
        assert untouched["state"] == "waiting"
        assert (accepted["state"], late["receipts"], late["followups"]) == ("accepted", 1, 1)
        save(peer, late)
        facts = dict(first=early, other_before=untouched, other_after=late, other=str(peer))
        print("early", early["receipts"], "late", late["receipts"], "followups", late["followups"])
    save(folder, facts)
    print(folder)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
