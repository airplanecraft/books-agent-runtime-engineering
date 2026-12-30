"""Launch the local runner with this copy of the policy.
Book: Chapter 16, section 16.1
Run: python my-alert/run_policy.py check
"""
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    policy = Path(__file__).resolve().with_name("policy.py")
    raise SystemExit(subprocess.call([sys.executable, "run.py", "16", *sys.argv[1:],
                                      "--policy", str(policy)]))
