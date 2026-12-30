"""Verify all four exercise answers offline.
Book: Chapter 2, section 2.3
Run: python tests/test_solutions.py
"""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class Solutions(unittest.TestCase):
    def test_solutions(self) -> None:
        cases = {
            "solutions/ch01_ex1.py": ["Inbox 1 1 r1", "Inbox 2 1 r1", "First file unchanged True"],
            "solutions/ch01_ex2.py": ["2", "0", "unknown"],
            "solutions/ch02_ex1.py": ["brief-001 s1 a1", "brief-001 s9 a2"],
            "solutions/ch02_ex2.py": ["2", "Missing card"],
        }
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "Runtime Lab"
            shutil.copytree(Path(__file__).resolve().parents[1], root,
                            ignore=shutil.ignore_patterns("work", "__pycache__"))
            for script, expected in cases.items():
                actual = subprocess.check_output([sys.executable, script], cwd=root, text=True)
                self.assertEqual([line for line in actual.splitlines() if not line.startswith(str(root.resolve()))],
                                 expected)


if __name__ == "__main__":
    unittest.main()
