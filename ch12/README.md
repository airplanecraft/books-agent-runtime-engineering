# Traces, Model Usage, and Cost Limits

From the folder containing run.py, use Python 3.11.

    python run.py 12 demo
    python run.py 12 change
    python run.py 12 check

Each command prints its output folder under work/12. To submit the entry
check, edit the generated answers.json and supply its absolute path with
`python run.py 12 check --answers "/absolute/path/to/answers.json"`.
Question choices use zero-based indices.

ledger.py (Listing 12.1) runs the fixed local model, per-task budget and
in-memory SQLite inbox. Prices are arbitrary practice units per token.
main.py writes artifacts and gate.py scores the entry check. Read the trace
or report with a text editor. To clear an experiment, remove its own output
folder after saving any answer sheet you wish to keep.
