"""Exercise the learner entry point in an isolated lab.
Book: Chapter 16, section 16.3
Run: python -m unittest discover -s tests -p test_ch16.py
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class InventoryTest(unittest.TestCase):
    def test_delivery(self) -> None:
        source = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ["ch16", "solutions"]:
                shutil.copytree(source / name, root / name)
            shutil.copyfile(source / "run.py", root / "run.py")

            def call(*args: str, ok: bool = True) -> str:
                result = subprocess.run([sys.executable, *args], cwd=root,
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode, 0 if ok else 1, result.stderr)
                return result.stdout.strip().splitlines()[-1]

            reference = "solutions/ch16_ex1.py"
            before = call("run.py", "16", "demo")
            after = call("run.py", "16", "change", "--resume", before)
            call("solutions/ch16_ex2.py", before, after)
            report = Path(after) / "report.json"
            original = report.read_bytes()
            decisions = json.loads(original)
            self.assertEqual(decisions[0]["action"], "hold")
            decisions[0]["action"] = "retry"
            report.write_text(json.dumps(decisions))
            result = call("solutions/ch16_ex2.py", before, after, ok=False)
            self.assertEqual(result, "REVIEW revised snapshot")
            report.write_bytes(original)
            call("run.py", "16", "check", "--policy", reference)
            wrong = (root / reference).read_text().replace("return current == approval",
                                                           "return True")
            (root / "wrong.py").write_text(wrong)
            bad = call("run.py", "16", "check", "--policy", "wrong.py", ok=False)
            self.assertFalse(json.loads((Path(bad) / "report.json").read_text())["late"])
            scoped = (root / reference).read_text().replace(
                "if not eligible:", "if len(rows) > 3:\n        return None\n    if not eligible:")
            (root / "short.py").write_text(scoped)
            bad = call("run.py", "16", "check", "--policy", "short.py", ok=False)
            self.assertFalse(json.loads((Path(bad) / "report.json").read_text())["selection"])
            tie = (root / reference).read_text().replace(
                "latest[0] if all(r == latest[0] for r in latest) else None", "latest[-1]")
            (root / "last.py").write_text(tie)
            bad = call("run.py", "16", "check", "--policy", "last.py", ok=False)
            self.assertFalse(json.loads((Path(bad) / "report.json").read_text())["selection"])

    def test_policy_requires_file(self) -> None:
        source = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                [sys.executable, str(source / "ch16/main.py"), "check",
                 "--policy", str(source / "ch16/starter")],
                cwd=tmp, capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("policy.py", result.stderr)
            self.assertNotIn("Traceback", result.stderr)
