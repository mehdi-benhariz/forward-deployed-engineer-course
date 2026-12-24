"""Lesson 1: read the raw files exactly as the customer sent them."""
import re
from pathlib import Path


def all_policies() -> str:
    return "\n\n".join(p.read_text() for p in sorted(Path("data/policies").glob("*.md")))


def order_rows(question: str) -> str:
    """Every line of the export that starts with an order number in the question."""
    header, *rows = Path("data/orders.csv").read_text().splitlines()
    wanted = re.findall(r"\b1\d{3}\b", question)
    found = [row for row in rows if row.split(",")[0] in wanted]
    return "\n".join([header, *found]) if found else "No order number in the question."
