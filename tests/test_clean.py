from datetime import date

import pytest

from assistant.clean import parse_date
from assistant.load import read_orders


@pytest.mark.parametrize("text", ["2026-04-03", "03/04/2026", "3 Apr 26"])
def test_three_formats_one_date(text):
    assert parse_date(text) == date(2026, 4, 3)


def test_unknown_format_is_an_error_not_a_guess():
    with pytest.raises(ValueError):
        parse_date("April 3rd")


def test_export_counts():
    orders, issues, read, repeats = read_orders()
    assert (read, repeats, len(orders)) == (53, 3, 50)
    assert issues == [("data/orders.csv", "1050", "customer is missing")]
