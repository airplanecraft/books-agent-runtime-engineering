# Processes, Sessions, and Task Identity

Use Python 3.11 from the folder containing run.py. All runs work offline.

| File | Purpose | Command |
| --- | --- | --- |
| main.py, Listing 2.1 | Start two workers | `python run.py 02 demo` |
| worker.py | Write one event per worker in the same session | `python run.py 02 change` |
| main.py | Group a new set of attempts | `python run.py 02 check` |

The demo prints `brief-001 s2 a2`. To use a real local handoff, run
`python run.py 01 demo`, then replace FOLDER with the first printed path
in `python run.py 02 demo --from "FOLDER"`. Keep the quotes. Only the
original case and report from a demo in this lab are accepted. The seed
contains the same fields, version 1 and one recorded delivery.
The last output line gives the new folder under work/02.

For check, replace GROUPS in `python run.py 02 check --answer "GROUPS"`.
Keep group and letter order, use commas without spaces, and write ? for
an unresolved row. PASS means the grouping matches.

Exercises are in the book. Run the references after trying them.

```sh
python solutions/ch02_ex1.py
python solutions/ch02_ex2.py
python tests/test_ch02.py
python tests/test_ch02_record.py
```
