"""Account for one local delivery.
Book: Chapter 12, section 12.1
Run: python run.py 12 demo
"""
import sqlite3


# region: reserve
def reserve(left: int, rate: int | None) -> int | None:
    if rate is None:
        return None
    ceiling = 10 * rate
    if ceiling > left:
        return None
    return ceiling
# endregion


def experiment(limit: int, rate: int | None) -> tuple[list, dict]:
    if limit < 0 or (rate is not None and rate < 0):
        raise ValueError("Budget and price must be nonnegative.")
    events: list[dict] = []
    left = limit
    case = ("north", "desk-17", "2026-06-08", 1)
    notice = {"id": "notice-8", "version": 1,
              "text": "The east door opens at nine."}
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE inbox (task TEXT PRIMARY KEY, body TEXT)")
    task = "|".join(map(str, case))
    reason = "ACK"
    for attempt in (1, 2):
        def event(span: str, **fields: object) -> None:
            events.append(dict(trace=task, attempt=attempt,
                               span=f"{attempt}.{span}", **fields))

        hold = reserve(left, rate)
        if hold is None:
            reason = "NO_PRICE" if rate is None else "BUDGET_STOP"
            event("stop", reason=reason)
            break
        left -= hold
        event("reserve", held=hold, available=left)
        event("read", source=notice["id"], version=notice["version"])
        # Fixed meter returned by the local model stand-in.
        tokens = 6
        cost = tokens * rate
        left += hold - cost
        event("model", tokens=tokens, cost=cost, available=left)
        inserted = db.execute("INSERT OR IGNORE INTO inbox VALUES (?,?)",
                              (task, notice["text"])).rowcount
        db.commit()
        event("request", receipt="r1", inserted=inserted,
              reply="lost" if attempt == 1 else "ack")
    deliveries = db.execute("SELECT count(*) FROM inbox").fetchone()[0]
    db.close()
    models = [e for e in events if e["span"].endswith(".model")]
    requests = [e for e in events if e["span"].endswith(".request")]
    report = dict(model_calls=len(models), requests=len(requests),
                  deliveries=deliveries, available=left,
                  unit_price=rate, spent=sum(e["cost"] for e in models),
                  stop=reason)
    return events, report
