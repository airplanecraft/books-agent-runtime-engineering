"""Exercise the chapter in a private working folder.
Book: Chapter 1, section 1.3
Run: python tests/test_ch01_records.py
"""
import json
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

MAIN = Path(__file__).resolve().parents[1] / "ch01/main.py"


class Records(unittest.TestCase):
    def setUp(self) -> None:
        root = tempfile.TemporaryDirectory(prefix="Runtime Lab ")
        self.addCleanup(root.cleanup)
        self.root = Path(root.name).resolve()

    def invoke(self, *arguments: str, success: bool = True) -> str:
        result = subprocess.run([sys.executable, MAIN, *arguments], cwd=self.root,
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0 if success else 2, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_demo(self) -> None:
        folder = Path(self.invoke("demo").splitlines()[0])
        self.assertEqual(folder.parent, self.root / "work/01")
        case = json.loads((folder / "case.json").read_text())
        report = json.loads((folder / "report.json").read_text())
        self.assertEqual(report, dict(case, schema=1, task_id="brief-001",
                                      session_id="s1", attempt_id="a1", deliveries=1))
        self.assertEqual(case["recipient_id"], "desk-17")
        self.assertNotEqual(str(folder), self.invoke("demo").splitlines()[0])

    def test_two_copies(self) -> None:
        first = Path(self.invoke("change").splitlines()[0])
        second = Path(self.invoke("change").splitlines()[0])
        file = first / "case.json"
        original = file.read_text()
        file.write_text(original.replace("desk-17", "desk-18"))
        self.invoke("change", "--resume", str(second), success=False)
        self.assertIn("desk-18", self.invoke("change", "--resume", str(first)))
        self.assertEqual((second / "case.json").read_text(), original)
        self.assertFalse((second / "inbox.json").exists())
        self.invoke("change", "--resume", str(first), success=False)

    def test_invalid(self) -> None:
        folder = Path(self.invoke("change").splitlines()[0])
        for invalid in ["bad", "{}", '{"edition":true}']:
            (folder / "case.json").write_text(invalid)
            self.invoke("change", "--resume", str(folder), success=False)
        self.invoke("change", "--resume", str(self.root), success=False)
        self.invoke("change", "--resume", str(folder / "case.json"), success=False)
        self.assertFalse((folder / "inbox.json").exists())

    def test_version(self) -> None:
        folder = Path(self.invoke("change").splitlines()[0])
        case = folder / "case.json"
        case.write_text(case.read_text().replace("desk-17", "desk-18"))
        for version in (True, 2, None):
            (folder / "manifest.json").write_text(json.dumps(dict(schema=version, mode="change")))
            self.invoke("change", "--resume", str(folder), success=False)
        self.assertFalse((folder / "inbox.json").exists())

    def test_solutions(self) -> None:
        source = MAIN.parents[1]
        shutil.copy(source / "run.py", self.root)
        shutil.copytree(source / "ch01", self.root / "ch01")
        for name, lines in [("ex1", ["Inbox 1 1 r1", "Inbox 2 1 r1", "First file unchanged True"]), ("ex2", ["2", "0", "unknown"])]:
            path = source / "solutions" / f"ch01_{name}.py"
            output = subprocess.check_output([sys.executable, path], cwd=self.root, text=True)
            for line in lines:
                self.assertIn(line, output.splitlines())

    def test_check(self) -> None:
        self.assertIn("unavailable", self.invoke("check"))
        self.invoke("check", "zero", "one", "two", success=False)
        self.assertIn("3/3", self.invoke("check", "unknown", "one", "two"))


if __name__ == "__main__":
    unittest.main()
