"""Verify real child exits and independently reopen the final inbox.
Book: Chapter 5, section 5.1
Run: python -m unittest discover -s tests -p test_ch05.py
"""
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest


class RecoveryTest(unittest.TestCase):
    def test_histories_and_solutions(self) -> None:
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as scratch:
            lab = Path(scratch)
            shutil.copy(root / "run.py", lab)
            shutil.copytree(root / "ch05", lab / "ch05")
            (lab / "solutions").mkdir()
            for script in ["solutions/ch05_ex1.py", "solutions/ch05_ex2.py"]:
                shutil.copy(root / script, lab / script)

            def run(*args: str, check: bool = True) -> subprocess.CompletedProcess:
                return subprocess.run([sys.executable, *args], cwd=lab, capture_output=True,
                                      check=check, text=True, timeout=10)

            for action in ("demo", "change", "check"):
                folder = Path(run("run.py", "05", action).stdout.splitlines()[-1])
                report = folder / "report.json"
                histories = json.loads(report.read_text())["histories"]
                for point, result in histories.items():
                    expected = 1 if point == "before" else 2
                    self.assertEqual(result["exit_code"], 70 + expected)
                    self.assertEqual(result["first"], {"sender": "pending", "copies": expected - 1})
                    with sqlite3.connect(folder / point / "recipient.db") as inbox:
                        rows = inbox.execute("SELECT body FROM mail").fetchall()
                    self.assertEqual(rows, [("The east door opens at nine.",)] * expected)
            self.assertIn("-1 invalid count", run("solutions/ch05_ex1.py").stdout)
            self.assertEqual(run("solutions/ch05_ex2.py", str(report)).stdout.splitlines(),
                             ["before done 0 1", "after done 1 2"])
            self.assertNotEqual(run("run.py", "05", "rewind", check=False).returncode, 0)
