"""Harbor & Pine's tools, offered over MCP. Two tools, and both can only read."""
from mcp.server import MCPServer

from assistant.orders import find_order
from assistant.search import find_passages

server = MCPServer("harbor-and-pine")


@server.tool()
def search_policies(query: str) -> list[dict]:
    """Search the shop's current policies: returns, refunds, delivery, damage, warranty, cancelling, price match.
    Use a few plain words, such as "return window sofa". Returns passages with source IDs to cite."""
    return find_passages(query)


@server.tool()
def get_order(order_id: int) -> dict:
    """Look up one order by its number. Returns the item, status and dates, with a source ID to cite."""
    order = find_order(order_id)
    return order or {"error": f"There is no order {order_id}. Ask the customer to check the number."}


if __name__ == "__main__":
    server.run()          # stdio: the app starts this file and talks to it over stdin and stdout
