"""Exercise the HTTP adapter and review the deployment plan locally.
Book: Chapter 13, section 13.1
Run: python run.py 13 demo
"""
import argparse
import json
import tempfile
from http.client import HTTPConnection
from pathlib import Path
from threading import Thread
from uuid import UUID

from plan import prepare, remaining
from service import CASE, Handler, ThreadingHTTPServer


def probe(changed: bool) -> list[dict]:
    rows = []
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        worker = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02})
        worker.start()
        try:
            for method, path in [("GET", "/ping"), ("POST", "/invocations")]:
                conn = HTTPConnection(*server.server_address, timeout=3)
                case = dict(CASE, desk="desk-18") if changed else CASE
                try:
                    conn.request(method, path, json.dumps(case) if method == "POST" else None,
                                 {"Content-Type": "application/json"})
                    response = conn.getresponse()
                    rows.append(dict(method=method, path=path, status=response.status,
                                     body=json.load(response)))
                finally:
                    conn.close()
        finally:
            server.shutdown()
            worker.join()
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["demo", "change", "check", "plan", "live"])
    args = parser.parse_args()
    if args.mode == "live":
        parser.exit(2, "Live execution disabled. No AWS client configured.\n")
    base = Path.cwd() / "work/13"
    base.mkdir(exist_ok=True, parents=True)
    folder = Path(tempfile.mkdtemp(dir=base, prefix=args.mode + "-"))
    changed = args.mode == "change"
    plan = prepare(folder, "ARM64" if changed else "X86_64", "notice-runtime")
    report = dict(deployment=plan, cloud_requests=0)
    if args.mode in {"demo", "change", "check"}:
        rows = probe(changed)
        report["http"] = rows
        for row in rows:
            print(row["method"], row["path"], row["status"], json.dumps(row["body"]))
    if args.mode == "check":
        inventory = {"runtime": "absent", "zip-object": "lab-owned",
                     "lab-logs": "lab-owned", "bucket": "borrowed"}
        report["inventory_fixture"] = inventory
        report["pending_cleanup"] = remaining(inventory)
        print("Remaining:", ", ".join(report["pending_cleanup"]))
    report["session_plan"] = dict(runtimeSessionId=str(UUID(int=17)),
                                  operation="InvokeAgentRuntime", invoked=False)
    if args.mode == "plan":
        for key in ["plannedCreates", "borrowed", "costDrivers"]:
            print(key, ", ".join(plan["template"][key]))
    print("Package review:", ", ".join(plan["findings"]) or "PASS")
    (folder / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(folder.resolve())


if __name__ == "__main__":
    main()
