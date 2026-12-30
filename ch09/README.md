# Background Work, Deadlines, and Cancellation

From the Runtime Lab root, run `python run.py 09 demo` with Python 3.11.
Save its printed continuation command outside the run folder and close the
submitting terminal. In a new terminal in the same root, append
`--action poll` to the saved command to inspect the worker. The original
command releases it. Use `--action cancel` to stop or reconcile.
`--action expire` advances a waiting job to the controlled cutoff.
Each worker exits after a terminal decision or 15 idle minutes.
Use a fresh demo after idle-stop. Keep manifest.json, job.db and report.json.

`python run.py 09 change` submits and releases one independent example.
`python run.py 09 check` compares early and late stops on two same-name jobs.
state.py (Listing 9.1) records an early or late stop. worker.py enforces the
clock and release gate. main.py starts the detached process and checks the
folder and identifier. The chapter recording captures separate terminal sessions.
Run solutions/ch09_ex1.py and solutions/ch09_ex2.py with Python 3.11.
