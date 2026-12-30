"""Open or resume a local stock-alert investigation.
Book: Chapter 16, section 16.1
Run: python run.py 16 demo
"""
import argparse
import importlib.util
import shutil
import tempfile
from pathlib import Path
from types import ModuleType

from fixture import read, revise, seed, write
from grade import grade
from observed import example
from runtime import run


def load(path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location("warehouse_policy", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["demo", "change", "check"])
    parser.add_argument("--resume", type=Path)
    parser.add_argument("--policy", type=Path)
    args = parser.parse_args()
    if args.policy and (not args.policy.is_file() or args.policy.suffix != ".py"):
        parser.error("--policy needs a Python file such as my-alert/policy.py. Use --resume for a project directory.")
    base = Path.cwd() / "work/16"
    base.mkdir(parents=True, exist_ok=True)
    files = ("sources", "sender", "destination", "resources")
    root = Path(__file__).resolve().parent
    if args.resume:
        needed = ["policy.py"] if args.mode == "check" else [n + ".json" for n in files]
        if not args.resume.is_absolute() or not all((args.resume / n).is_file() for n in needed):
            parser.error("--resume requires an absolute project or snapshot with the needed files")
    folder = Path(tempfile.mkdtemp(prefix=args.mode + "-", dir=base))
    submitted = args.policy or (args.resume / "policy.py" if args.resume else None)
    status = 0
    if args.mode == "check":
        try:
            results = grade(folder, load(submitted or root / "starter/policy.py"))
        except NotImplementedError:
            print("OPEN implement all three functions in your policy.py")
            write(folder, "report", {"state": "open"})
            print(folder)
            return 0
        write(folder, "report", results)
        for case, passed in results.items():
            print("PASS" if passed else "REVIEW", case)
        status = int(not all(results.values()))
    else:
        if args.resume:
            for name in files:
                shutil.copyfile(args.resume / (name + ".json"), folder / (name + ".json"))
        else:
            seed(folder, "W17", 1, False)
        if args.mode == "change":
            revise(folder)
        policy_path = submitted or root / "starter/policy.py"
        shutil.copyfile(policy_path, folder / "policy.py")
        try:
            decisions = run(folder, load(policy_path))
        except NotImplementedError:
            if args.policy:
                parser.error("implement all three functions before running a shift")
            with tempfile.TemporaryDirectory() as temporary:
                baseline = Path(temporary)
                seed(baseline, "W17", 1, False)
                if args.mode == "change":
                    revise(baseline)
                if any(read(folder, n) != read(baseline, n) for n in files):
                    parser.error("supply a completed policy for a different shift")
            decisions = example(folder, args.mode == "change")
        for row in decisions:
            print(row["team"], row["action"], row["reason"], row["attempts_after"])
    print(folder)
    return status


if __name__ == "__main__":
    raise SystemExit(main())
