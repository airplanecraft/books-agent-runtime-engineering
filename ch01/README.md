# Agent Runtimes and Delivery Records

Use CPython 3.11 in the directory containing run.py. On Windows replace
python3.11 with py -3.11. All examples run offline.

## Section 1.2

The code in ch01/main.py (Listing 1.1) writes and reads the local test inbox.
Keep the demo folder for Chapter 2. Look for `Inbox rows 1`.

```sh
python3.11 doctor.py
python3.11 run.py 01 demo
```

## Section 1.3

Make two copies and edit only the first printed case.json. Replace desk-17
with desk-18. Replace FOLDER with the first copy's absolute folder path.

```sh
python3.11 run.py 01 change
python3.11 run.py 01 change
python3.11 run.py 01 change --resume "FOLDER"
python3.11 run.py 01 check
```

Replace A B C with three lowercase answers from the choices printed by check.

```sh
python3.11 run.py 01 check A B C
```

## Exercises and tests

```sh
python3.11 solutions/ch01_ex1.py
python3.11 solutions/ch01_ex2.py
python3.11 tests/test_ch01_records.py
```
