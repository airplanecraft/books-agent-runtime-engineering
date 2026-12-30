"""Exercise both permission decisions and the companion solutions.
Book: Chapter 11, section 11.3
Run: python -m unittest discover -s tests -p test_ch11.py
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TenantTests(unittest.TestCase):
    def run_script(self, *args: str) -> str:
        with tempfile.TemporaryDirectory() as folder:
            return subprocess.check_output([sys.executable, ROOT / args[0], *args[1:]],
                                           cwd=folder, text=True)

    def test_refusals(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            stdout = subprocess.check_output(
                [sys.executable, ROOT / "ch11/main.py", "change"], cwd=folder, text=True)
            report = json.loads((Path(stdout.splitlines()[-1]) / "report.json").read_text())
            self.assertEqual(["team mismatch", "action denied"],
                             [e["status"] for e in report["events"][2:]])
            self.assertFalse(any("text" in e for e in report["events"][2:]))
            self.assertEqual([[], []], [r["notes"] for r in report["records"]])

    def test_solutions(self) -> None:
        self.assertIn("Lee missing task", self.run_script("solutions/ch11_ex1.py"))
        output = self.run_script("solutions/ch11_ex2.py").splitlines()
        self.assertEqual(output, ["Sam action denied", "north []", "south []",
                                  "Lee saved", "north ['hinge inspected']", "south []"])
