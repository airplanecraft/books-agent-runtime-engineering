"""Check the public commands and read the receiver independently.
Book: Chapter 10, section 10.3
Run: python -m unittest discover -s tests -p test_ch10.py
"""
import json
import shutil
import sqlite3
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


class ConcurrencyTest(unittest.TestCase):
    def test_runs(self) -> None:
        with TemporaryDirectory() as tmp:
            lab = Path(tmp)
            shutil.copy(ROOT / "run.py", lab)
            shutil.copytree(ROOT / "ch10", lab / "ch10")
            for mode in ("demo", "change", "check"):
                result = subprocess.check_output(
                    [sys.executable, "run.py", "10", mode], cwd=lab, text=True)
                folder = Path(result.splitlines()[-1])
                report = json.loads((folder / "report.json").read_text())
                self.assertEqual(sorted(report["claims"].values()), [0, 1])
                self.assertEqual((report["early"], report["late"]), (0, 0))
                self.assertEqual(report["takeover"], 1)
                with sqlite3.connect(folder / "inbox.db") as db:
                    self.assertEqual(db.execute("SELECT body FROM inbox").fetchall(),
                                     [("The east door opens at nine.",)])
                expected = "running" if mode == "change" else "done"
                self.assertEqual(report["job"][0]["state"], expected)
                self.assertEqual(report["completion_attempted"], mode != "change")
                receipt = "conflict" if mode == "change" else "replay"
                self.assertEqual(report["receipts"], ["accepted", receipt])

    def test_solutions(self) -> None:
        for script in ("solutions/ch10_ex1.py", "solutions/ch10_ex2.py"):
            subprocess.run([sys.executable, ROOT / script], check=True,
                           capture_output=True)


if __name__ == "__main__":
    unittest.main()
