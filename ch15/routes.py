"""Simulate target delivery and queued function retries with separate clocks.
Book: Chapter 15, section 15.2
Run: python run.py 15 change
"""
from desk import Desk, MINUTE

SCHEDULER_AGE = 120
QUEUE_AGE = 120


def eligible(age: int, attempt: int, retries: int,
             limit: int) -> bool:
    # region: budget
    return age < limit and attempt <= 1 + retries
    # endregion


def route(desk: Desk, recipient: str, loss: bool = False,
          crash: bool = False, first_age: int = 0, scheduled: str = MINUTE) -> None:
    for delivery in (1, 2):
        age = first_age + 60 * (delivery - 1)
        if not eligible(age, delivery, 1, SCHEDULER_AGE):
            desk.record("scheduler_expired", age=age)
            break
        desk.record("queued", recipient=recipient, delivery=delivery, age=age)
        for attempt in (1, 2):
            queue_age = 60 * (attempt - 1)
            if not eligible(queue_age, attempt, 1, QUEUE_AGE):
                desk.record("queue_expired", age=queue_age)
                break
            desk.record("handler", recipient=recipient, attempt=attempt,
                        queue_age=queue_age, age=age + queue_age)
            try:
                desk.admit(recipient, age + queue_age, scheduled, crash)
            except RuntimeError:
                desk.record("function_error")
                crash = False
                continue
            break
        if loss and delivery == 1:
            desk.record("acceptance_reply_lost")
            continue
        break
