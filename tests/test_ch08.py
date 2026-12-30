"""Exercise the fixed-clock lab in a temporary copy.
Book: Chapter 8, section 8.1
Run: python -m unittest discover -s tests -p test_ch08.py
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ClockTests(unittest.TestCase):
    def test_lab(self) -> None:
        with tempfile.TemporaryDirectory() as name:
            lab = Path(name)
            shutil.copytree(ROOT / "ch08", lab / "ch08")
            shutil.copy(ROOT / "run.py", lab)

            def run(*args: str, ok: bool = True) -> subprocess.CompletedProcess:
                return subprocess.run([sys.executable, *args], cwd=lab,
                                      check=ok, capture_output=True, text=True)

            for clock, expected in (("08:59Z", "wait"), ("17:00+08:00", "eligible"),
                                    ("09:10Z", "expired")):
                out = run("run.py", "08", "demo", "--arrived", "2026-06-08T" + clock)
                path = Path(out.stdout.splitlines()[-1]) / "report.json"
                self.assertEqual(json.loads(path.read_text())["decision"], expected)
            bad = run("run.py", "08", "demo", "--arrived", "2026-06-08T09:00", ok=False)
            self.assertNotEqual(bad.returncode, 0)
            self.assertIn("offset", bad.stderr)
            self.assertIn("uncertain reconcile", run("run.py", "08", "change").stdout)
            self.assertIn("OPEN", run("run.py", "08", "check").stdout)
            shutil.copy(ROOT / "solutions/ch08_ex1.py", lab / "ch08/starter.py")
            self.assertEqual(run("run.py", "08", "check").stdout.count("PASS"), 8)
            result = run(str(ROOT / "solutions/ch08_ex2.py")).stdout
            self.assertEqual(result.count("merge"), 1)
            self.assertEqual(result.count("separate"), 2)
