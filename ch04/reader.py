"""Read both records in a newly started Python interpreter.
Book: Chapter 4, section 4.3
Run: python run.py 04 check
"""
import json
import sys
from pathlib import Path

from storage import receipts, restore

if __name__ == "__main__":
    folder = Path(sys.argv[1])
    print(json.dumps(dict(draft=restore(folder, sys.argv[2]), receipts=receipts(folder))))
