"""The only file that talks to the model."""
import anthropic

from assistant.config import MODEL

client = anthropic.Anthropic()


def ask(system: str, question: str) -> str:
    reply = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        system=system,
        messages=[{"role": "user", "content": question}],
    )
    if reply.stop_reason != "end_turn":
        raise RuntimeError(f"The model stopped early: {reply.stop_reason}")
    return "".join(block.text for block in reply.content if block.type == "text").strip()
