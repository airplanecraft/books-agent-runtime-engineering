"""Race two local workers and inspect both durable records.
Book: Chapter 10, section 10.1
Run: python run.py 10 demo
"""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import mkdtemp
from threading import Barrier

from store import TEXT, claim, deliver, finish, prepare, snapshot


def race(path: Path) -> dict[str, int]:
    gate = Barrier(2)

    def compete(name: str) -> int:
        gate.wait(timeout=10)
        return claim(path, name, 0, 0)

    with ThreadPoolExecutor(2) as pool:
        calls = {name: pool.submit(compete, name) for name in ("A", "B")}
        return {name: call.result() for name, call in calls.items()}


def experiment(folder: Path, changed: bool) -> dict:
    prepare(folder)
    jobs, inbox = folder / "jobs.db", folder / "inbox.db"
    claims = race(jobs)
    assert sorted(claims.values()) == [0, 1]
    old = next(name for name in claims if claims[name])
    new = next(name for name in claims if name != old)
    early = claim(jobs, new, 1, 4)
    takeover = claim(jobs, new, 1, 5)
    late = finish(jobs, old, 1, 6)
    first = deliver(inbox, TEXT)
    body = "Use the west door." if changed else TEXT
    second = deliver(inbox, body)
    done = finish(jobs, new, 2, 6) if second in ("replay", "accepted") else 0
    return dict(requester="Lee", source="notice-8 v1", edition=1,
                claims=claims, early=early, takeover=takeover, late=late,
                senders=[old, new], receipts=[first, second],
                completion_attempted=second != "conflict", completed=done,
                job=snapshot(jobs, "SELECT * FROM job"),
                inbox=snapshot(inbox, "SELECT * FROM inbox"))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("demo", "change", "check"))
    mode = parser.parse_args().mode
    base = Path("work/10")
    base.mkdir(parents=True, exist_ok=True)
    folder = Path(mkdtemp(prefix=mode + "-", dir=base)).resolve()
    report = experiment(folder, mode == "change")
    (folder / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    print("claim counts", sorted(report["claims"].values()))
    print("takeover at ticks 4 and 5", report["early"], report["takeover"])
    print("late completion", report["late"])
    print("desk receipts", *report["receipts"])
    print("job state", report["job"][0]["state"])
    if mode == "check":
        assert (report["early"], report["takeover"], report["late"]) == (0, 1, 0)
        assert report["completed"] == 1 and len(report["inbox"]) == 1
        assert report["receipts"] == ["accepted", "replay"]
        print("checks passed")
    print(folder)


if __name__ == "__main__":
    main()
