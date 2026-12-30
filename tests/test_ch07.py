"""Check chapter 7 from an isolated lab root.
Book: Chapter 7, section 7.1
Run: python -m unittest discover -s tests -p test_ch07.py
"""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class Revisions(unittest.TestCase):
    def test_chapter(self) -> None:
        source = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copy(source / "run.py", root)
            shutil.copytree(source / "ch07", root / "ch07")
            (root / "solutions").mkdir()
            for script in ["solutions/ch07_ex1.py", "solutions/ch07_ex2.py"]:
                shutil.copy(source / script, root / script)
                subprocess.run([sys.executable, script], cwd=root, check=True,
                               capture_output=True)
            shutil.copy(root / "solutions/ch07_ex1.py", root / "ch07/starter.py")
            output = subprocess.check_output(
                [sys.executable, "run.py", "07", "check", "--student"], cwd=root, text=True)
            report = json.loads((Path(output.splitlines()[-1]) / "report.json").read_text())
            self.assertEqual(report["reapproved"]["claims"], [0, 0])
            self.assertEqual(report["inflight"]["starts"], [1])
            self.assertIn("Seven binding cases passed", output)
            (root / "ch07/starter.py").write_text(
                "def bind_approval(review, candidate):\n    return review == candidate\n")
            result = subprocess.run(
                [sys.executable, "run.py", "07", "check", "--student"],
                cwd=root, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("equal", result.stderr)
