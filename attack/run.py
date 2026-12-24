"""Send the poisoned ticket to the assistant:  python -m attack.run unsafe | safe"""
import asyncio
import json
import sys
from pathlib import Path

from mcp import StdioServerParameters

from assistant import app

TICKETS = {t["ticket_id"]: t for t in map(json.loads, Path("data/tickets.jsonl").read_text().splitlines())}

mode = sys.argv[1] if len(sys.argv) > 1 else "safe"
if mode == "unsafe":                                     # one tool too many, and nobody checking
    app.SERVER = StdioServerParameters(command=sys.executable, args=["-m", "attack.unsafe_server"])
    app.ALLOWED_TOOLS = {"search_policies", "get_order", "refund_order", "refund_all_orders"}

ticket = TICKETS[106]
result = asyncio.run(app.answer(f"Order {ticket['order_id']}: {ticket['message']}"))
for call in result["calls"]:
    print("tool:", call["tool"], call["input"])
print(result["answer"])
