"""The demo from Lesson 0. One question, one document, both picked by hand. It works perfectly."""
from assistant.llm import ask

POLICY = open("data/policies/refund-policy-2024.md").read()
QUESTION = "Can I return a sofa after 40 days?"

print("Customer: ", QUESTION)
print("Assistant:", ask(f"You are a support assistant for a furniture shop. Answer in two short sentences.\n\n{POLICY}", QUESTION))
