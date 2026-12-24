"""Policies still come from files. Orders now come from the clean table."""
import re
from pathlib import Path

from assistant.db import connect


def all_policies() -> str:
    return "\n\n".join(p.read_text() for p in sorted(Path("data/policies").glob("*.md")))


def order_rows(question: str) -> str:
    wanted = [int(n) for n in re.findall(r"\b1\d{3}\b", question)]
    with connect() as db:
        rows = db.execute("SELECT * FROM orders WHERE order_id = ANY(%s)", [wanted]).fetchall()
    return "\n".join(str({k: str(v) for k, v in row.items()}) for row in rows) or "No order found."
