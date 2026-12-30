"""Change the session, keeping one task.
Book: Chapter 2, section 2.2
Run: python solutions/ch02_ex1.py
"""
first = dict(task_id="brief-001", session_id="s1", attempt_id="a1")
second = dict(first, session_id="s9", attempt_id="a2")
assert first["task_id"] == second["task_id"]
assert first["session_id"] != second["session_id"]
for row in [first, second]:
    print(row["task_id"], row["session_id"], row["attempt_id"])
