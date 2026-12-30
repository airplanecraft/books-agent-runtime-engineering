# Concurrent Workers and Conditional Writes

From Runtime Lab, run `python run.py 10 demo`, `python run.py 10 change` or
`python run.py 10 check` with Python 3.11. Each uses fresh local databases.
The final line identifies the folder containing jobs.db, inbox.db and report.json.
Demo and check race two threads with separate connections. Their names can swap.
Change gives the second sender a different body. The receiver preserves the first.
Ticks are integers supplied by the driver. The desk is a local stand-in.
Listing source: store.py (Listing 10.1), region takeover. main.py runs the experiment.
