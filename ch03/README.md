# Model Decisions and Tool Calls

From the directory containing run.py, use Python 3.11 (Windows: py -3.11).
The examples read two local notices. Model proposals are fixed Python data.

    python3.11 run.py 03 demo
    python3.11 run.py 03 demo --from "FOLDER"
    python3.11 run.py 03 change
    python3.11 run.py 03 check

Replace FOLDER with the absolute Chapter 2 demo directory. Without it, the
program reads ch03/seed. Each command prints a fresh work directory.
Keep the successful demo's input.json, events.jsonl, report.json and draft.json.
Only the demo and the opening variant produce drafts.

Section 3.1 follows two proposals in loop.py. Section 3.2 compares editions
from notices.py (Listing 3.1). Listing 3.2 in loop.py checks the citation in section 3.3.
Edit select_source in starter.py and rerun check for exercise 1. For exercise
2 place your script beside loop.py and import run and load as in the question.
The reference scripts under solutions run directly from the lab folder.

    python3.11 solutions/ch03_ex1.py
    python3.11 solutions/ch03_ex2.py
