"""Record a clean handoff and negative controls.
Book: Chapter 2, section 2.1
Run: python tests/test_ch02_record.py
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class Handoff(unittest.TestCase):
    def test_record(self) -> None:
        with tempfile.TemporaryDirectory(prefix="Runtime Lab ") as temp:
            root = Path(temp).resolve()
            source = Path(__file__).resolve().parents[1]
            for name in ("ch01", "ch02"):
                shutil.copytree(source / name, root / name)
            shutil.copy(source / "run.py", root)
            folder = ""
            for args in [["01", "demo"], ["02", "demo"], ["02", "demo", "--from", "SOURCE"],
                         ["02", "change"], ["02", "check"], ["02", "check", "--answer", "AC,B,?"],
                         ["02", "check", "--answer", "AB,C,?"], ["02", "demo", "--from", "missing"]]:
                command = [folder if value == "SOURCE" else value for value in args]
                run = subprocess.run([sys.executable, "run.py", *command], cwd=root,
                                     text=True, capture_output=True)
                self.assertEqual(run.returncode != 0, args[-1] in ("AB,C,?", "missing"))
                lines = run.stdout.splitlines()
                evidence = dict(args=command, stdout=lines, stderr=run.stderr, status=run.returncode)
                if args[0] == "01":
                    folder = lines[0]
                elif run.returncode == 0 and args[1] != "check":
                    events = (Path(lines[-1]) / "events.jsonl").read_text().splitlines()
                    evidence["events"] = [json.loads(line) for line in events]
                    self.assertIn("brief-001 s1 a1", lines)
                print(json.dumps(evidence).replace(str(root), "<lab>"))


if __name__ == "__main__":
    unittest.main()
