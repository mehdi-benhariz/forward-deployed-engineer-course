"""Lesson 4: answer only from sources we found, and check every citation."""
import re

from assistant.config import TODAY
from assistant.llm import ask
from assistant.orders import orders_in
from assistant.search import search_policies

SYSTEM = """You help support agents at Harbor & Pine, a furniture shop.
Answer in one to three short sentences, using only the sources below. Today is {today}.
After each fact, cite its source ID in square brackets, like [delivery-policy#delivery-cost].
If the sources don't answer the question, say: I can't find that in our policies.

SOURCES
{sources}"""

CITATION = re.compile(r"\[([a-z0-9#-]+)\]")


def check_citations(text: str, sources: list[dict]) -> str:
    """A citation only counts if we really showed that source to the model."""
    cited = set(CITATION.findall(text))
    unknown = cited - {s["source_id"] for s in sources}
    if unknown:
        return f"needs a person: made-up source {', '.join(sorted(unknown))}"
    return "ok" if cited else "needs a person: no source given"


def answer(question: str) -> dict:
    sources = search_policies(question) + orders_in(question)
    listed = "\n".join(f"[{s['source_id']}] {s['body']}" for s in sources)
    text = ask(SYSTEM.format(today=TODAY, sources=listed), question)
    return {"answer": text, "check": check_citations(text, sources), "sources": sources}
