"""Start a temporary workspace for the two exercises.
Book: Chapter 4, section 4.3
Run: python ch04/rehearse.py
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from selection import selected
from storage import restore, store, trial

with TemporaryDirectory() as tmp:
    folder = Path(tmp)
    draft = selected(None)
    # Add your experiment here, still indented.
