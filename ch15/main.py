"""Trace two local queues and reconcile an independent recipient ledger.
Book: Chapter 15, section 15.3
Run: python run.py 15 check
"""
import argparse
import json
from pathlib import Path
from tempfile import mkdtemp

from desk import Desk, MINUTE, TEXT
from routes import route
from inventory import teardown


def save(folder: Path, name: str, value: object) -> None:
    (folder / name).write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def run(folder: Path, mode: str) -> dict:
    desk = Desk(folder)
    recipients = ["Lee", "Sam"]
    save(folder, "case.json", dict(task="desk-17", team="north", recipients=recipients,
                                   scheduled=MINUTE, edition=1, notice="notice-8",
                                   version=1, text=TEXT, deadline_seconds=180))
    for name in recipients:
        fault = mode == "change" and name == "Lee"
        route(desk, name, loss=fault, crash=fault)
    for job, in desk.db.execute("select id from jobs order by id").fetchall():
        status = desk.poll(job, 120)
        desk.record("poll", job=job, status=status)
        if status == "reserved":
            desk.record("recovery", job=job)
            desk.start(job, 120)
        if mode != "check" or job == 1:
            desk.finish(job, 125)
    if mode == "check":
        desk.record("queued", recipient="Jo", delivery=1, age=100)
    desk.disable()
    desk.record("schedule_stopped")
    if mode == "check":
        desk.record("handler", recipient="Jo", attempt=1, queue_age=30, age=130)
        desk.admit("Jo", 130, MINUTE)
        desk.finish(2, 130)
    evidence = []
    for job, key in desk.db.execute("select id, key from jobs order by id"):
        evidence.append(dict(job=job, key=json.loads(key), status=desk.poll(job, 180)))
    save(folder, "reconciliation.json", evidence)
    desk.record("evidence_exported")
    save(folder, "inventory.json", teardown(mode == "check"))
    stages = [e["stage"] for e in desk.events]
    with (folder / "events.jsonl").open("w", encoding="utf-8") as output:
        for event in desk.events:
            output.write(json.dumps(event) + "\n")
    observed = [e for e in desk.events if e["stage"] != "receipt" or mode != "change"]
    save(folder, "operator-log.json", observed)
    report = dict(queued=stages.count("queued"), handlers=stages.count("handler"),
                  starts=stages.count("start"), receipts=len(desk.inbox.execute(
                      "select id from receipts").fetchall()), disabled=stages.count("disabled"),
                  cloud_charges=None, cloud_resources_checked=False)
    save(folder, "report.json", report)
    desk.db.close()
    desk.inbox.close()
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["plan", "demo", "change", "check"])
    mode = parser.parse_args().mode
    root = Path("work/15")
    root.mkdir(parents=True, exist_ok=True)
    folder = Path(mkdtemp(prefix=mode + "-", dir=root)).resolve()
    if mode == "plan":
        result = dict(schedule="one-time UTC", target="async Lambda", cloud_calls=0,
                      scheduler_age=120, lambda_age=120, retries_each=1, deadline=180)
        save(folder, "report.json", result)
    else:
        result = run(folder, mode)
    for key, value in result.items():
        print(key, value)
    print(folder)


if __name__ == "__main__":
    main()
