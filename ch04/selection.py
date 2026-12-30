"""Read the selected June 8 draft and its supporting records.
Book: Chapter 4, section 4.1
Run: python run.py 04 demo
"""
import json
from pathlib import Path

SEED = Path(__file__).resolve().with_name("seed")


def selected(source: Path | None) -> dict:
    folder = source or SEED
    if source and (source.parent != Path.cwd() / "work/03"
                   or source.resolve() != source or not source.name.startswith("demo-")):
        raise ValueError("Use the original Chapter 3 demo directory.")
    for name in ("input.json", "report.json", "events.jsonl", "draft.json"):
        path = folder / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Missing original {name}.")
        rows = path.read_text().splitlines()
        reference = (SEED / name).read_text().splitlines()
        if name.endswith(".jsonl"):
            actual = [json.loads(row) for row in rows]
            expected = [json.loads(row) for row in reference]
        else:
            actual = json.loads("\n".join(rows))
            expected = json.loads("\n".join(reference))
        if json.dumps(actual, sort_keys=True) != json.dumps(expected, sort_keys=True):
            raise ValueError(f"{name} differs from the selected June 8 records.")
    return actual
