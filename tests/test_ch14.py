"""Verify two-process recovery and both independent solutions.
Book: Chapter 14, section 14.3
Run: python -m unittest discover -s tests -p test_ch14.py
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Recovery(unittest.TestCase):
    def test_comparison(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            run = subprocess.run([sys.executable, str(ROOT / "ch14/main.py"),
                                  "check"], cwd=directory, capture_output=True,
                                 text=True, check=True)
            folder = Path(run.stdout.splitlines()[-1])
            report = json.loads((folder / "report.json").read_text())
            good = report["normal"]
            self.assertFalse(good["history"][1]["inserted"])
            self.assertEqual(good["tasks"][0]["state"], "done")
            self.assertEqual(len(good["receiver"]), 1)
            self.assertEqual(report["opaque"]["history"][1]["calls"], 0)
            conflict = report["conflict"]
            self.assertEqual(conflict["tasks"][0]["state"], "pending")
            self.assertEqual(conflict["receiver"][0]["version"], 2)

    def test_solutions(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            for path, expected in [
                ("solutions/ch14_ex1.py",
                 ["True", "True", "False", "{'edition': 1}", "{'edition': 2}"]),
                ("solutions/ch14_ex2.py",
                 ["close", "review conflict", "pause: delivery may have expired"])
            ]:
                output = subprocess.check_output([sys.executable, str(ROOT / path)],
                                                 cwd=directory, text=True)
                self.assertEqual(output.splitlines(), expected)
