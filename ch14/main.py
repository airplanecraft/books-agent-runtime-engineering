"""Launch two isolated Python sessions and inspect their saved rows.
Book: Chapter 14, section 14.2
Run: python run.py 14 demo
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from session import KEY
from store import connect
from contextlib import closing


def inspect(path: Path) -> list[dict]:
    with closing(connect(path)) as db:
        return [dict(key=key, **json.loads(body))
                for key, body in db.execute("SELECT k, body FROM items")]


def experiment(path: Path, scenario: str) -> dict:
    path.mkdir()
    history = []
    for who in ("A", "B"):
        cmd = [sys.executable, str(Path(__file__).with_name("session.py")),
               str(path), who, scenario]
        event = json.loads(subprocess.check_output(cmd, text=True))
        history.append(event)
    tasks = inspect(path / "tasks.sqlite")
    receiver = inspect(path / "inbox.sqlite")
    return dict(key=KEY, history=history, tasks=tasks, receiver=receiver)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["demo", "change", "check"])
    args = parser.parse_args()
    base = Path("work/14").resolve()
    base.mkdir(parents=True, exist_ok=True)
    root = Path(tempfile.mkdtemp(prefix=args.mode + "-", dir=base))
    scenarios = {"demo": ["normal"], "change": ["opaque"],
                 "check": ["normal", "opaque", "conflict"]}
    report = {}
    for scenario in scenarios[args.mode]:
        run = experiment(root / scenario, scenario)
        report[scenario] = run
        event = run["history"][1]
        print(scenario, event["task"], event["result"], len(run["receiver"]))
    (root / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(root)


if __name__ == "__main__":
    main()
