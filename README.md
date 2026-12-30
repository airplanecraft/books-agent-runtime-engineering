# AI Agent Runtime Engineering, Step by Step · Runtime Lab

Code repository: https://github.com/airplanecraft/books-agent-runtime-engineering

Choose **Code → Download ZIP** on GitHub or use `runtime-lab.zip` from the book. Extract the archive. For the exact paths in Chapter 1, name the extracted project folder `Runtime Lab` and put it in Downloads. Open a terminal in the folder containing
`doctor.py` and `run.py`. Use CPython 3.11. No network, pip, or credentials
are needed. The lab only handles fictional records on this computer.

On macOS or Linux run

```sh
python3.11 doctor.py
python3.11 run.py 01 demo
python3.11 run.py 02 demo
```

In Windows PowerShell run

```powershell
py -3.11 doctor.py
py -3.11 run.py 01 demo
py -3.11 run.py 02 demo
```

Read [Chapter 1](ch01/README.md) and [Chapter 2](ch02/README.md)
for the variations. Save the first demo directory for the handoff.
Use only lab files. Keep the original archive if you want to start over.
To reset, extract another copy in an empty folder. Keep any work you need.

See ERRATA.md for corrections. Code is licensed under the MIT License.

## From an attempt to a draft

Try `python3.11 run.py 03 demo` or `py -3.11 run.py 03 demo` for
a fresh, local example. To carry a real lab record forward, copy the
directory on the last line of the Chapter 2 demo. Replace FOLDER with
that directory, including the full path, and keep the quotes.

```sh
python3.11 run.py 03 demo --from "FOLDER"
```

See [Chapter 3](ch03/README.md) for the source selection exercises.
The model responses are scripted. The file reads and checks run locally.
The optional `python-warmup.py` covers loops and dictionaries.

## From a draft to recovery

Run each command from this directory, replacing NN with two digits.
For a short route try 01, 05, 06 and 14. Each chapter from 04 onward
can start from its own fixture. Chapter 04 also accepts the original
Chapter 03 demo folder with --from. Use fresh copies for exercises.

```sh
python3.11 run.py NN demo
python3.11 run.py NN change
python3.11 run.py NN check
```

In 09, demo starts a waiting process. Run the command it prints to
release that particular job before leaving. An unrelated change starts
a different job. A check that prints OPEN leaves an implementation for
you to complete. Read the chapter README before using a solution.
In 05, provide the path to report.json from check when running
solutions/ch05_ex2.py. No exercise requires AWS credentials.

To check the original distribution from an untouched extraction run

```sh
python3.11 -m unittest discover -s tests
```
