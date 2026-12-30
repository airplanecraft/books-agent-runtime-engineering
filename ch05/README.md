# Crash Recovery and Missing Receipts

From the Runtime Lab folder use Python 3.11.

    python run.py 05 demo
    python run.py 05 change
    python run.py 05 check

The worker.py (Listing 5.1) boundary surrounds the receiving transaction.
The main.py parent seeds fresh databases in work/05 and runs two real
child processes per history. Each command prints its absolute folder last.
Keep report.json for the snapshots and the .db files for the final state.
Remove the printed folder when finished if you no longer need that run.

    python solutions/ch05_ex1.py
    python solutions/ch05_ex2.py "PATH_TO_CHECK_REPORT"

Replace PATH_TO_CHECK_REPORT with the absolute path to the check folder's
report.json. No network, account or prior chapter output is required.
