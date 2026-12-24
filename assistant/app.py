"""Lesson 1: the thinnest version that goes all the way through."""
from assistant.config import TODAY
from assistant.data import all_policies, order_rows
from assistant.llm import ask

SYSTEM = """You help support agents at Harbor & Pine, a furniture shop.
Draft a short reply to the customer, using only the policies and order below.
Today is {today}.

POLICIES
{policies}

ORDER
{order}"""


def answer(question: str) -> str:
    system = SYSTEM.format(today=TODAY, policies=all_policies(), order=order_rows(question))
    return ask(system, question)
