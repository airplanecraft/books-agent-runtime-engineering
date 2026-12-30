"""Check local queue, recovery, cutoff and inventory evidence.
Book: Chapter 15, section 15.3
Run: python -m unittest discover -s tests -p test_ch15.py
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Operations(unittest.TestCase):
    def test_routes(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copy(ROOT / "run.py", root)
            shutil.copytree(ROOT / "ch15", root / "ch15")
            for mode, counts in [("demo", [2, 2, 2, 2]), ("change", [3, 4, 2, 2]),
                                 ("check", [3, 3, 2, 1])]:
                result = subprocess.check_output([sys.executable, "run.py", "15", mode],
                                                 cwd=root, text=True)
                folder = Path(result.splitlines()[-1])
                report = json.loads((folder / "report.json").read_text())
                self.assertEqual([report[k] for k in ["queued", "handlers", "starts",
                                                       "receipts"]], counts)
                self.assertEqual(report["disabled"], int(mode == "check"))
                inventory = json.loads((folder / "inventory.json").read_text())
                self.assertEqual(inventory["still_present"], ["shared-log"])
                rows = json.loads((folder / "reconciliation.json").read_text())
                self.assertEqual([r["key"][1] for r in rows], ["Lee", "Sam"])
                self.assertEqual(rows[-1]["status"], "expired" if mode == "check" else "received")
            bad = subprocess.run([sys.executable, "run.py", "15", "deploy"], cwd=root,
                                 capture_output=True)
            self.assertNotEqual(bad.returncode, 0)

    def test_exercises(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            for path, expected in [
                ("solutions/ch15_ex1.py", ["119 60 eligible", "119 61 business deadline",
                                            "119 120 queue expired", "120 0 scheduler expired"]),
                ("solutions/ch15_ex2.py", ["['log-blue']", "[]", "billing pending; recheck next day"])]:
                output = subprocess.check_output([sys.executable, ROOT / path], cwd=temp, text=True)
                self.assertEqual(output.splitlines(), expected)
