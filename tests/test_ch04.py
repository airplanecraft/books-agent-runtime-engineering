"""Exercise the chapter with isolated runs and a damaged handoff.
Book: Chapter 4, section 4.3
Run: python -m unittest discover -s tests -p test_ch04.py
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CheckpointTests(unittest.TestCase):
    def test_paths(self) -> None:
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp:
            lab = Path(temp)
            for name in ("ch03", "ch04", "solutions"):
                shutil.copytree(root / name, lab / name)
            shutil.copy(root / "run.py", lab)

            def run(*args: str, valid: bool = True) -> str:
                p = subprocess.run([sys.executable, *args], cwd=lab, text=True, capture_output=True)
                self.assertEqual(p.returncode, 0 if valid else 1, p.stderr)
                return p.stdout

            prior = Path(run("run.py", "03", "demo").splitlines()[-1])
            default = Path(run("run.py", "04", "demo").splitlines()[-1])
            joined = Path(run("run.py", "04", "demo", "--from", str(prior)).splitlines()[-1])
            self.assertEqual((default / "report.json").read_bytes(), (joined / "report.json").read_bytes())
            for mode in ("change", "check"):
                output = run("run.py", "04", mode)
                self.assertIn("Inbox rows: 1", output)
                if mode == "change":
                    self.assertIn("Other reader sees: The east door opens at nine.", output)
            original = json.loads((prior / "draft.json").read_text())
            for field in ("text", "recipient_id", "business_date", "source_id"):
                (prior / "draft.json").write_text(json.dumps(dict(original, **{field: "wrong"})))
                run("run.py", "04", "demo", "--from", str(prior), valid=False)
            self.assertIn("No saved draft", run("solutions/ch04_ex1.py"))
            self.assertIn("Use the south entrance.", run("solutions/ch04_ex2.py"))


if __name__ == "__main__":
    unittest.main()
