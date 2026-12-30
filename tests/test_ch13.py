"""Verify local requests, stopped deployment and exercise solutions.
Book: Chapter 13, section 13.1
Run: python -m unittest discover -s tests -p test_ch13.py
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ChapterTest(unittest.TestCase):
    def test_workflow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "ch13", root / "ch13")
            shutil.copy(ROOT / "run.py", root)
            for mode in ["demo", "change", "check", "plan"]:
                out = subprocess.check_output([sys.executable, "run.py", "13", mode],
                                              cwd=root, text=True)
                report = json.loads((Path(out.splitlines()[-1]) / "report.json").read_text())
                self.assertEqual(report["cloud_requests"], 0)
                self.assertEqual(report["deployment"]["entries"], ["service.py"])
                if mode == "change":
                    self.assertEqual([r["status"] for r in report["http"]], [200, 422])
                    self.assertEqual(report["deployment"]["findings"], ["CPU_MISMATCH"])
                if mode == "demo":
                    self.assertEqual(report["http"][1]["body"]["text"], "The east door opens at nine.")
                if mode == "check":
                    self.assertEqual(report["pending_cleanup"], ["zip-object", "lab-logs"])
            blocked = subprocess.run([sys.executable, "run.py", "13", "live"], cwd=root,
                                     capture_output=True)
            self.assertEqual(blocked.returncode, 2)
            role = subprocess.check_output([sys.executable, "-c",
                "import sys;sys.path.insert(0,'ch13');from plan import prepare;"
                "from pathlib import Path;print(prepare(Path('.'),'X86_64','other')['findings'])"],
                cwd=root, text=True)
            self.assertIn("ROLE_MISMATCH", role)

    def test_solutions(self) -> None:
        for script, expected in [("solutions/ch13_ex1.py", "scheduled function"),
                                 ("solutions/ch13_ex2.py", "runtime, zip-object")]:
            with tempfile.TemporaryDirectory() as tmp:
                out = subprocess.check_output([sys.executable, ROOT / script], cwd=tmp, text=True)
                self.assertIn(expected, out)
