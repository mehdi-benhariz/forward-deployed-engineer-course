"""The only file that talks to the model."""
import anthropic

from assistant.config import MODEL

client = anthropic.AsyncAnthropic()


async def next_step(system: str, messages: list, tools: list):
    """One turn: the model either answers or asks for tools."""
    reply = await client.messages.create(
        model=MODEL, max_tokens=16000, system=system, messages=messages, tools=tools
    )
    if reply.stop_reason not in ("end_turn", "tool_use"):
        raise RuntimeError(f"The model stopped early: {reply.stop_reason}")
    return reply


def text_of(reply) -> str:
    return "".join(block.text for block in reply.content if block.type == "text").strip()
