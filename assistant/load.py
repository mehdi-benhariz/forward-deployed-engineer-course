"""Load the export into Postgres:  python -m assistant.load"""
import csv
import re
from pathlib import Path

from assistant.clean import clean_order
from assistant.db import connect_as_admin

INSERT = """INSERT INTO orders VALUES (%(order_id)s, %(order_date)s, %(customer)s, %(email)s,
    %(item)s, %(quantity)s, %(total_gbp)s, %(status)s, %(delivered_on)s)"""


def read_orders(path="data/orders.csv"):
    """Return clean orders, a list of problems, and what we counted on the way."""
    orders, issues, read, repeats = {}, [], 0, 0
    for row in csv.DictReader(Path(path).open()):
        read += 1
        ref = row["order_id"]
        try:
            order = clean_order(row)
        except ValueError as error:
            issues.append((path, ref, str(error)))
            continue
        if order["order_id"] in orders:
            if orders[order["order_id"]] == order:
                repeats += 1                                   # an exact copy is safe to skip
            else:
                issues.append((path, ref, "two different rows share this ID"))
            continue
        if order["customer"] is None:
            issues.append((path, ref, "customer is missing"))
        orders[order["order_id"]] = order
    return orders, issues, read, repeats


def read_policies(folder="data/policies"):
    """Cut each policy into its sections. A section is small enough to read and big enough to mean something."""
    for path in sorted(Path(folder).glob("*.md")):
        text = path.read_text()
        title = re.search(r"^# (.+)", text).group(1)
        current = "\nStatus: current" in text
        for heading, slug, body in re.findall(r"^## (.+?) \{#(.+?)\}\n\n(.+?)\n*(?=^## |\Z)", text, re.M | re.S):
            yield f"{path.stem}#{slug}", title, heading, body.strip(), current


def main(path="data/orders.csv"):
    orders, issues, read, repeats = read_orders(path)
    passages = list(read_policies())
    with connect_as_admin() as db:                                      # one transaction: all of it, or none
        db.execute(Path("schema.sql").read_text())
        for table in ("orders", "data_issues", "passages"):
            db.execute(f"DELETE FROM {table}")          # not TRUNCATE: that makes every reader wait
        with db.cursor() as cur:
            cur.executemany(INSERT, list(orders.values()))
            cur.executemany("INSERT INTO data_issues VALUES (%s, %s, %s)", issues)
            cur.executemany("INSERT INTO passages VALUES (%s, %s, %s, %s, %s)", passages)
        stored = db.execute("SELECT count(*) AS n FROM orders").fetchone()["n"]
        assert stored == read - repeats - sum("missing" not in i[2] for i in issues), "rows went missing"
    print(f"rows read          {read}")
    print(f"exact copies       {repeats}")
    print(f"orders stored      {stored}")
    print(f"policy passages    {len(passages)} ({sum(not p[4] for p in passages)} out of date)")
    print(f"needs a person     {len(issues)}")
    for source, ref, problem in issues:
        print(f"  {source} order {ref}: {problem}")


if __name__ == "__main__":
    main()
