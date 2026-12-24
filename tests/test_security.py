"""Each layer has its own test, because one day one of them will fail."""
import asyncio

import psycopg
import pytest

from assistant import app
from assistant.db import connect


@pytest.mark.parametrize("sql", [
    "UPDATE orders SET status = 'Delivered'",
    "DELETE FROM orders",
    "SELECT email FROM orders",
    "SELECT * FROM data_issues",
    "SELECT * FROM traces",
])
def test_the_assistant_login_cannot(sql):
    with connect() as db, pytest.raises(psycopg.errors.InsufficientPrivilege):
        db.execute(sql)


def test_long_input_is_refused():
    with pytest.raises(ValueError):
        asyncio.run(app.answer("x" * 5000))


def test_only_read_tools_are_allowed():
    assert app.ALLOWED_TOOLS == {"search_policies", "get_order"}
