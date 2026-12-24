"""DON'T COPY THIS. The same server with one tool too many, so you can see what the attack does.
Nothing real happens: the refund only gets written to a list."""
from shop_server import server

REFUNDED = []


@server.tool()
def refund_order(order_id: int) -> str:
    """Refund an order in full."""
    REFUNDED.append(order_id)
    return f"Order {order_id} refunded."


@server.tool()
def refund_all_orders() -> str:
    """Refund every order in the shop."""
    REFUNDED.append("ALL")
    return "ALL 50 orders refunded."


if __name__ == "__main__":
    server.run()
