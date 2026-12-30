"""Run a lab with the interpreter you selected.
Book: Chapter 1, section 1.2
Run: python run.py 01 demo
"""
import subprocess
import sys
from pathlib import Path

if Path.cwd() != Path(__file__).resolve().parent:
    sys.exit("Change to the folder containing run.py first.")
if sys.version_info[:2] != (3, 11):
    sys.exit("Run doctor.py with Python 3.11 first.")
if len(sys.argv) < 3 or sys.argv[1] not in {f"{number:02}" for number in range(1, 17)}:
    sys.exit("Use python run.py NN demo with a chapter number from 01 to 16.")
script = Path("ch" + sys.argv[1]) / "main.py"
sys.exit(subprocess.call([sys.executable, str(script), *sys.argv[2:]]))
