"""The model asks for tools, and we decide what runs."""
import re
import sys

from mcp import Client, StdioServerParameters

from assistant.config import TODAY
from assistant.db import READER_URL
from assistant.llm import next_step, text_of

# The server gets the settings it needs, by name. It never sees the model key.
SERVER = StdioServerParameters(command=sys.executable, args=["shop_server.py"],
                               env={"DATABASE_URL": READER_URL, "TODAY": str(TODAY)})
MAX_TURNS = 6
MAX_QUESTION = 2000                                       # characters
ALLOWED_TOOLS = {"search_policies", "get_order"}          # anything else is refused, whatever the server offers

SYSTEM = f"""You help support agents at Harbor & Pine, a furniture shop. Today is {TODAY}.
Use the tools to look things up. If the question has an order number, call get_order.
If it is about a rule, call search_policies. Many questions need both.
Then answer in one to three short sentences, using only what the tools returned.
After each fact, cite its source_id in square brackets, like [delivery-policy#delivery-cost].
If the tools don't answer the question, say: I can't find that in our policies."""

CITATION = re.compile(r"\[([a-z0-9#-]+)\]")


def check_citations(text: str, shown: set[str]) -> str:
    """A citation only counts if a tool really returned that source."""
    cited = set(CITATION.findall(text))
    if cited - shown:
        return f"needs a person: made-up source {', '.join(sorted(cited - shown))}"
    return "ok" if cited else "needs a person: no source given"


async def answer(question: str) -> dict:
    if len(question) > MAX_QUESTION:
        raise ValueError(f"The question is longer than {MAX_QUESTION} characters")
    messages, calls, shown = [{"role": "user", "content": question}], [], set()
    async with Client(SERVER) as mcp:
        tools = [{"name": t.name, "description": t.description, "input_schema": t.input_schema}
                 for t in (await mcp.list_tools()).tools if t.name in ALLOWED_TOOLS]
        for _ in range(MAX_TURNS):
            reply = await next_step(SYSTEM, messages, tools)
            wanted = [block for block in reply.content if block.type == "tool_use"]
            if not wanted:
                break
            messages.append({"role": "assistant", "content": reply.content})
            results = []
            for call in wanted:
                if call.name not in ALLOWED_TOOLS:
                    raise PermissionError(f"The model asked for {call.name}, which is not allowed")
                result = await mcp.call_tool(call.name, call.input)
                text = "\n".join(part.text for part in result.content if part.type == "text")
                shown |= set(re.findall(r'"source_id": ?"([^"]+)"', text))
                calls.append({"tool": call.name, "input": call.input})
                results.append({"type": "tool_result", "tool_use_id": call.id,
                                "content": text, "is_error": bool(result.is_error)})
            messages.append({"role": "user", "content": results})
        else:
            raise RuntimeError(f"No answer after {MAX_TURNS} turns")
    draft = text_of(reply)
    return {"answer": draft, "check": check_citations(draft, shown), "calls": calls}
