"""Check the identity of the Chapter 2 demo before reading a notice.
Book: Chapter 3, section 3.1
Run: python run.py 03 demo
"""
import json
from pathlib import Path

SEED = Path(__file__).resolve().with_name("seed")


def read(source: Path, name: str) -> dict:
    file = source / name
    if file.is_symlink() or not file.is_file():
        raise ValueError
    return json.loads(file.read_text(encoding="utf-8"))


def load(source: Path | None) -> dict:
    if source is not None and (source.parent != Path.cwd() / "work/02"
                               or source.resolve() != source or not source.name.startswith("demo-")):
        raise ValueError
    case = read(source or SEED, "case.json")
    report = read(source or SEED, "report.json")
    if not isinstance(case, dict) or not isinstance(report, dict):
        raise ValueError
    if json.dumps(case, sort_keys=True) != json.dumps(read(SEED, "case.json"), sort_keys=True):
        raise ValueError
    attempts = report.get("attempts")
    if (type(report.get("schema")) is not int or report["schema"] != 1
            or report.get("mode") != "demo" or not isinstance(attempts, list) or len(attempts) != 2):
        raise ValueError
    for number, row in enumerate(attempts, 1):
        expected = {k: case[k] for k in ("recipient_id", "business_date", "edition")}
        expected.update(task_id="brief-001", session_id=f"s{number}", attempt_id=f"a{number}")
        if not isinstance(row, dict) or type(row.get("edition")) is not int or any(
                row.get(k) != value for k, value in expected.items()):
            raise ValueError
    return dict(case, task_id=attempts[0]["task_id"])
