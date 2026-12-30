"""Check receiver evidence in isolated command runs.
Book: Chapter 6, section 6.3
Run: python -m unittest discover -s tests -p test_ch06.py
"""
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ChapterSix(unittest.TestCase):
    def call(self, folder: str, script: str, *args: str) -> str:
        return subprocess.check_output([sys.executable, ROOT / script, *args],
                                       cwd=folder, text=True)

    def test_decisions(self) -> None:
        with TemporaryDirectory() as folder:
            output = self.call(folder, "ch06/main.py", "check")
            path = Path(output.splitlines()[-1])
            report = json.loads((path / "report.json").read_text())
            for variant, result, count in [
                ("same", "replay", 2), ("changed", "conflict", 2),
                ("expired", "hold_expired", 1), ("opaque", "hold_unqueryable", 1)
            ]:
                row = report[variant]
                self.assertEqual((row["result"], row["requests"], row["rows"]),
                                 (result, count, 1))
                self.assertEqual((path / variant / "receipt.json").exists(), variant == "same")
            with sqlite3.connect(path / "changed/recipient.db") as db:
                self.assertEqual(db.execute("SELECT body FROM inbox").fetchone(),
                                 ("The east door opens at nine.",))

    def test_solutions(self) -> None:
        with TemporaryDirectory() as folder:
            self.assertEqual(self.call(folder, "solutions/ch06_ex1.py").splitlines(),
                             ["accepted 1", "accepted 2", "replay 2", "3 2"])
            lines = self.call(folder, "solutions/ch06_ex2.py").splitlines()
            self.assertEqual(lines, ["3 same replay 2 1 confirmed",
                                     "4 same hold_expired 1 1 pending"])
