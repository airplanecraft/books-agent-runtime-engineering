"""Verify offline accounting and incident grading.
Book: Chapter 12, section 12.1
Run: python -m unittest discover -s tests -p test_ch12.py
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ChapterTests(unittest.TestCase):
    def test_accounting(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            def invoke(*args: str) -> tuple[Path, dict]:
                result = subprocess.check_output(
                    [sys.executable, ROOT / "ch12/main.py", *args],
                    cwd=tmp, text=True)
                folder = Path(result.splitlines()[-1])
                return folder, json.loads((folder / "report.json").read_text())
            folder, report = invoke("demo")
            normal = report["normal"]
            self.assertEqual([normal[k] for k in
                              ("model_calls", "requests", "deliveries", "spent")],
                             [2, 2, 1, 12])
            self.assertNotIn("east door", (folder / "normal.jsonl").read_text())
            _, changed = invoke("change")
            self.assertEqual(changed["unknown"]["unit_price"], None)
            self.assertEqual(changed["tight"]["stop"], "BUDGET_STOP")
            sheet = Path(tmp) / "answers.json"
            for answers, status in [([0]*8, "REVIEW"), ([1,0,1,1,0,1,0,1], "PASS")]:
                sheet.write_text(json.dumps(answers))
                self.assertEqual(invoke("check", "--answers", str(sheet))[1]["status"], status)
            for index, section in [(3, "09.2"), (4, "08.1")]:
                items = [1,0,1,1,0,1,0,1]
                items[index] ^= 1
                sheet.write_text(json.dumps(items))
                report = invoke("check", "--answers", str(sheet))[1]
                self.assertEqual(report["review"], [section])
            for script, expected in [("solutions/ch12_ex1.py", "32 2 24 ACK"),
                                     ("solutions/ch12_ex2.py", "None 0 0 NO_PRICE")]:
                out = subprocess.check_output([sys.executable, ROOT/script], cwd=tmp, text=True)
                self.assertIn(expected, out)
