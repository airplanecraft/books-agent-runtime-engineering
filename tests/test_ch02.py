"""Run the chapter in an isolated copy.
Book: Chapter 2, section 2.3
Run: python tests/test_ch02.py
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class Identity(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory(prefix="Runtime Lab ")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        shutil.copytree(Path(__file__).resolve().parents[1] / "ch02", self.root / "ch02")

    def invoke(self, *args: str, success: bool = True) -> str:
        result = subprocess.run([sys.executable, "ch02/main.py", *args],
                                cwd=self.root, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout if success else result.stderr

    def test_workers(self) -> None:
        for mode, session in [("demo", "s2"), ("change", "s1")]:
            output = self.invoke(mode)
            self.assertIn(f"brief-001 {session} a2", output)
            directory = Path(output.splitlines()[-1])
            rows = (directory / "events.jsonl").read_text().splitlines()
            first, second = map(json.loads, rows)
            self.assertNotEqual(first["pid"], second["pid"])
            self.assertEqual(first["task_id"], second["task_id"])
            self.assertEqual(second["attempt_id"], "a2")

    def test_import(self) -> None:
        source = self.root / "work/01/demo-one"
        shutil.copytree(self.root / "ch02/seed", source)
        self.assertIn("brief-001 s2 a2", self.invoke("demo", "--from", str(source)))
        report = source / "report.json"
        original = json.loads(report.read_text())
        for key, value in [("schema", True), ("recipient_id", "desk-99"), ("deliveries", 0)]:
            report.write_text(json.dumps({**original, key: value}))
            self.assertIn("STOP", self.invoke("demo", "--from", str(source), success=False))
        for path in [source / "missing", source / "case.json", self.root / "ch02/seed"]:
            self.assertIn("STOP", self.invoke("demo", "--from", str(path), success=False))
        report.unlink()
        self.assertIn("STOP", self.invoke("demo", "--from", str(source), success=False))

    def test_quiz(self) -> None:
        self.assertIn("D ", self.invoke("check"))
        self.assertIn("PASS", self.invoke("check", "--answer", "AC,B,?"))
        self.assertIn("REVIEW", self.invoke("check", "--answer", "AB,C,?", success=False))
        self.assertIn("REVIEW", self.invoke("check", "--answer", "AC,B,D", success=False))

    def test_solutions(self) -> None:
        for name in ("ex1", "ex2"):
            subprocess.run([sys.executable, str(Path(__file__).resolve().parents[1] / f"solutions/ch02_{name}.py")],
                           cwd=self.root, check=True, capture_output=True)


if __name__ == "__main__":
    unittest.main()
