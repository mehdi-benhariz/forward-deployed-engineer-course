"""Turn one messy export row into one clean row, or say exactly why we can't."""
from datetime import date, datetime

# The customer confirmed day comes first: 03/04/2026 is 3 April.
DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d %b %y"]


def parse_date(text: str) -> date | None:
    if not text:
        return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"unknown date format: {text!r}")


def clean_order(row: dict) -> dict:
    return {
        "order_id": int(row["order_id"]),
        "order_date": parse_date(row["order_date"]),
        "customer": row["customer"] or None,
        "email": row["email"] or None,
        "item": row["item"],
        "quantity": int(row["quantity"]),
        "total_gbp": row["total_gbp"],
        "status": row["status"],
        "delivered_on": parse_date(row["delivered_date"]),
    }
