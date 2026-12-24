from assistant.db import connect

# Only what an agent needs to answer. No name, email or price leaves the database.
FIND = "SELECT order_id, item, status, order_date, delivered_on FROM orders WHERE order_id = %s"


def find_order(order_id: int) -> dict | None:
    with connect() as db:
        order = db.execute(FIND, [order_id]).fetchone()
    return order and {"source_id": f"order-{order_id}", **{k: str(v) for k, v in order.items()}}
