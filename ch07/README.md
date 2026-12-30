# Source revisions and human approval

From the Runtime Lab root with Python 3.11, run `python run.py 07 demo`, `python run.py 07 change` and `python run.py 07 check`. Each command creates a separate folder in work/07 and prints its absolute path. Each case has a sender.db and a JSON copy of the original review. report.json summarizes the observed claims and starts. There is no recipient service in this exercise.

draft.json is the recorded Chapter 3 demo draft. The editor applies a local west-entrance fixture. The reviewer decision is supplied. A sender start records permission to begin and does not establish receipt.

- store.py (Listing 7.1) makes each conditional claim and records its start in the same transaction.
- main.py runs the fixed interleavings on separate database connections.
- starter.py contains the exercise signature. After implementing it, use `python run.py 07 check --student`.

Delete an individual work/07 run folder after inspecting it to clean up.
