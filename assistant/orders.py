import re

from assistant.db import connect


def orders_in(question: str) -> list[dict]:
    """The orders mentioned in the question, as sources the assistant can cite."""
    wanted = [int(n) for n in re.findall(r"\b1\d{3}\b", question)]
    with connect() as db:
        rows = db.execute(
            "SELECT order_id, item, status, order_date, delivered_on FROM orders WHERE order_id = ANY(%s)",
            [wanted],
        ).fetchall()
    return [{"source_id": f"order-{r['order_id']}", "body": ", ".join(f"{k}: {v}" for k, v in r.items())} for r in rows]
