"""A trace has to be honest about failures and quiet about people."""
import asyncio
from types import SimpleNamespace as Fake

import pytest

from assistant import app
from assistant.trace import Trace

USAGE = Fake(input_tokens=10, output_tokens=5)
ASK_ORDER = Fake(usage=USAGE, content=[Fake(type="tool_use", id="1", name="get_order", input={"order_id": "not a number"})])
ANSWER = Fake(usage=USAGE, content=[Fake(type="text", text="It was cancelled.")])


@pytest.fixture
def saved(monkeypatch):
    rows = []
    monkeypatch.setattr(Trace, "save", lambda self, outcome: rows.append((outcome, self)))
    return rows


def test_a_failed_tool_shows_even_when_the_model_answers(monkeypatch, saved):
    replies = iter([ASK_ORDER, ANSWER])

    async def fake_model(*_):
        return next(replies)

    monkeypatch.setattr(app, "next_step", fake_model)
    asyncio.run(app.answer("Where is Amira's order?"))
    outcome, trace = saved[0]
    assert outcome == "tool error"
    assert [s["failed"] for s in trace.steps] == [False, True, False]
    assert trace.input_tokens == 20
    assert "Amira" not in str(trace.steps)


def test_a_crash_still_leaves_a_trace(monkeypatch, saved):
    async def broken_model(*_):
        raise TimeoutError

    monkeypatch.setattr(app, "next_step", broken_model)
    with pytest.raises(BaseException):
        asyncio.run(app.answer("Hello?"))
    assert saved[0][0] != "ok"
