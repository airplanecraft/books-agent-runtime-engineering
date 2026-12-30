"""Run the fixed two-team task fixture.
Book: Chapter 11, section 11.1
Run: python run.py 11 demo
"""
import argparse
import json
import tempfile
from pathlib import Path

from policy import Context, call, seed


def experiment(mode: str) -> dict:
    rows = seed()
    north, south = Context("Lee"), Context("Sam")
    request = dict(action="read", task="desk-17")
    cases = [(north, request), (south, request)]
    if mode in ("change", "check"):
        cases += [(north, dict(request, team="south")),
                  (south, dict(request, action="note", text="checked"))]
    if mode == "check":
        cases += [(north, dict(request, action="note", text="checked")),
                  (Context("Taylor"), request)]
    events = [call(rows, ctx, req) for ctx, req in cases]
    return dict(events=events, records=[dict(tenant=t, task=k, **row)
                for (t, k), row in rows.items()])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("demo", "change", "check"))
    args = parser.parse_args()
    report = experiment(args.mode)
    if args.mode == "check":
        expected = ["read", "read", "team mismatch", "action denied",
                    "saved", "unknown principal"]
        assert [e["status"] for e in report["events"]] == expected
        assert [r["notes"] for r in report["records"]] == [["checked"], []]
        assert [e["text"] for e in report["events"][:2]] == [
            "The east door opens at nine.", "The west door opens at nine."]
    root = Path.cwd() / "work/11"
    root.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix=args.mode + "-", dir=root))
    (folder / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    for event in report["events"]:
        print(event["principal"], event["action"], event["status"], *(
            [event["text"]] if "text" in event else []))
    print(folder)


if __name__ == "__main__":
    main()
