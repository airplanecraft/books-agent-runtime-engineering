"""Test what another turn would buy when the model keeps requesting a read.
Book: Chapter 3, section 3.3
Run: python solutions/ch03_ex2.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch03"))
from handoff import load
from loop import run


for limit in (2, 3):
    result, events, draft = run(load(None), "repeat", limit)
    reads = sum("tool_result" in e for e in events)
    print(limit, reads, result, draft)
