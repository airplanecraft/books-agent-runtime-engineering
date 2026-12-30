"""Exercise detached workers through separate client processes.
Book: Chapter 9, section 9.1
Run: python -m unittest discover -s tests -p test_ch09.py
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Jobs(unittest.TestCase):
    def test_clients(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            def run(*args: str, ok: bool = True) -> str:
                proc = subprocess.run([sys.executable, *args], cwd=tmp,
                                      capture_output=True, text=True)
                self.assertEqual(proc.returncode == 0, ok, proc.stderr)
                return proc.stdout

            script = str(ROOT / "ch09/main.py")
            folder = Path(run(script, "demo").splitlines()[-1])
            job = json.loads((folder / "manifest.json").read_text())["job"]
            resume = (script, "change", "--resume", str(folder), "--job")
            run(*resume, "wrong", ok=False)
            self.assertIn("waiting 0 0", run(*resume, job, "--action", "poll"))
            self.assertIn("accepted 1 0", run(*resume, job))
            self.assertIn("reconcile 1 1", run(*resume, job, "--action", "cancel"))
            self.assertIn("early 0 late 1 followups 1", run(script, "check"))
            self.assertIn("expired 0", run(str(ROOT / "solutions/ch09_ex1.py")))
            self.assertIn("reconcile 1 1", run(str(ROOT / "solutions/ch09_ex2.py")))
