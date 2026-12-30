# Chapter 14 · Cross-Session Recovery with DynamoDB

From the Runtime Lab folder containing `run.py`, use Python 3.11.

```sh
python run.py 14 demo
python run.py 14 change
python run.py 14 check
python solutions/ch14_ex1.py
python solutions/ch14_ex2.py
python -m unittest discover -s tests -p test_ch14.py
```

Each run prints its report folder under `work/14/`. Inspect the receiver rows separately from the task rows. Delete that run folder when you finish. Each scenario starts from the Chapter 3 east-door seed values. Processes A and B start separately. A drops the acknowledgment after the destination commits. B reopens the files. The harness reads the destination to evaluate even the opaque case, where B has no such access.

## Implementation

- store.py (Listing 14.1) uses a SQLite primary key and a conditional insert. Each file contains a single table. The local return value distinguishes insertion from a key conflict.
- session.py runs one process at a time. Session B reads a committed notice after a conditional create, compares every field and conditionally finishes the pending task. The controlled destination's entire delivery effect is one immutable record. The opaque case models an outside service with no safe recovery interface.
- main.py starts the processes sequentially and exports both databases to report.json. The controlled fault is injected locally. The experiment makes no AWS requests and sends no messages.

## DynamoDB mapping

For an authorized deployment based on the Chapter 13 runtime, use two run-specific base tables in one Region. Each has a simple string partition key named `k`. Create the pending task with a conditional put. Protect the inbox put with `attribute_not_exists(k)`; handle a failed condition by reading the existing item and comparing all expected fields. Use `GetItem` with `ConsistentRead=true` for reconciliation. Finish with a conditional update requiring pending state and the original expected payload. The execution role needs the corresponding item operations on these two tables plus required log access. The local runner does not provision, authorize or remove AWS resources. SQLite does not simulate IAM failures, network ambiguity, throttling, replication or DynamoDB response formats.

- [AWS DynamoDB core components and primary keys](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.CoreComponents.html)
- [AWS conditional puts and updates](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html)
- [AWS supported read consistency options](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html)
