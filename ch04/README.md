# Chapter 4 · Task State and SQLite Transactions

From the Runtime Lab root with Python 3.11:

    python run.py 04 demo
    python run.py 04 change
    python run.py 04 check

For the handoff, append `--from` and the full original Chapter 3 demo folder path to the first command. The standalone seed contains the same selected June 8 draft and its supporting records. Every run prints a new local folder under work/04. Its sender.db, inbox.db and report.json are disposable.

- main.py runs the experiments and checks the fresh reader’s result.
- selection.py tests the original input, tool events, draft and status against the fixed selection in seed/.
- storage.py (Listing 4.1 and Listing 4.2) binds the insert and the lookup.
- reader.py opens the databases in a fresh interpreter.
- solutions/ch04_ex1.py and solutions/ch04_ex2.py run from the root.
