"""The demo from Lesson 0. One question, one document, both picked by hand. It works perfectly."""
import asyncio

from assistant.llm import next_step, text_of

POLICY = open("data/policies/refund-policy-2024.md").read()
QUESTION = "Can I return a sofa after 40 days?"

print("Customer: ", QUESTION)
system = f"You are a support assistant for a furniture shop. Answer in two short sentences.\n\n{POLICY}"
reply = asyncio.run(next_step(system, [{"role": "user", "content": QUESTION}], []))
print("Assistant:", text_of(reply))
