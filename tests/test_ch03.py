"""Run the Chapter 3 handoff, boundaries and independent exercise offline.
Book: Chapter 3, section 3.3
Run: python tests/test_ch03.py
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "ch03"))
from loop import run
from notices import select_source
from challenge import grade


class Decisions(unittest.TestCase):
    def test_policy(self) -> None:
        self.assertTrue(all(dict(grade(select_source)).values()))
        case = {"recipient_id": "desk-17", "business_date": "2026-06-14"}
        for proposal, result in [
            ({"action": "read_notice", "source_id": "../anything"}, "DENIED"),
            ({"action": "send"}, "BAD_SHAPE"),
            (dict(action="draft", source_id="notice-8", version=1, text="anything"), "UNSUPPORTED"),
        ]:
            outcome, events, draft = run(case, reply=lambda *_: proposal)
            self.assertEqual((outcome, draft), (result, None))
            self.assertNotIn("tool_result", events[0])

    def test_untrusted_reply(self) -> None:
        for changed in ({"version": 7}, {"text": "Invented."}):
            def alter(messages: list, scenario: str) -> dict:
                if len(messages) == 1:
                    return dict(action="read_notice", source_id="notice-8")
                row = messages[-1]["content"]
                row.update(changed)
                return dict(action="draft", source_id=row["source_id"], version=row["version"], text=row["text"])
            outcome, events, draft = run({"recipient_id": "desk-17", "business_date": "2026-06-14"}, reply=alter)
            self.assertEqual((outcome, draft), ("UNSUPPORTED", None))
            self.assertEqual(events[0]["tool_result"]["text"], "The east door opens at nine.")
            self.assertEqual(events[0]["tool_result"]["version"], 1)

    def test_lab(self) -> None:
        with tempfile.TemporaryDirectory(prefix="Runtime Lab ") as scratch:
            root = Path(scratch).resolve()
            for name in ("ch02", "ch03", "solutions"):
                shutil.copytree(CODE / name, root / name)
            shutil.copy(CODE / "run.py", root)

            def launch(*args: str, ok: bool = True) -> list[str]:
                proc = subprocess.run([sys.executable, *args], cwd=root, text=True, capture_output=True)
                self.assertEqual(proc.returncode == 0, ok, proc.stderr)
                lines = proc.stdout.splitlines()
                record = dict(args=args, stdout=lines, stderr=proc.stderr, status=proc.returncode)
                if lines and Path(lines[-1]).is_dir() and args[1] == "03":
                    folder = Path(lines[-1])
                    record["files"] = {
                        str(path.relative_to(folder)): [json.loads(line) for line in path.read_text().splitlines()]
                        if path.suffix == ".jsonl" else json.loads(path.read_text())
                        for path in sorted(folder.rglob("*")) if path.is_file()
                    }
                print(json.dumps(record).replace(str(root), "<lab>"))
                return lines

            previous = Path(launch("run.py", "02", "demo")[-1])
            seed = Path(launch("run.py", "03", "demo")[-1])
            folder = Path(launch("run.py", "03", "demo", "--from", str(previous))[-1])
            self.assertEqual((seed / "draft.json").read_bytes(), (folder / "draft.json").read_bytes())
            variants = Path(launch("run.py", "03", "change")[-1])
            self.assertTrue((variants / "opening/draft.json").is_file())
            for name, stop in [("missing", "UNSUPPORTED"), ("repeat", "STEP_LIMIT")]:
                self.assertFalse((variants / name / "draft.json").exists())
                self.assertEqual(json.loads((variants / name / "report.json").read_text())["result"], stop)
            self.assertIn("OPEN:", " ".join(launch("run.py", "03", "check")))
            shutil.copy(root / "solutions/ch03_ex1.py", root / "ch03/starter.py")
            self.assertEqual(sum(s.startswith("PASS ") for s in launch("run.py", "03", "check")), 7)
            self.assertEqual(launch("solutions/ch03_ex2.py"), ["2 2 STEP_LIMIT None", "3 3 STEP_LIMIT None"])
            report = previous / "report.json"
            data = json.loads(report.read_text())
            data["attempts"][0]["recipient_id"] = "desk-99"
            report.write_text(json.dumps(data))
            launch("run.py", "03", "demo", "--from", str(previous), ok=False)


if __name__ == "__main__":
    unittest.main()
