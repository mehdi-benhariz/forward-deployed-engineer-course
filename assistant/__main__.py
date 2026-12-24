"""Run it:  python -m assistant "Can I return order 1012?" """
import asyncio
import sys

from assistant.app import answer

if len(sys.argv) != 2:
    sys.exit('Usage: python -m assistant "your question"')
result = asyncio.run(answer(sys.argv[1]))
for call in result["calls"]:
    print("tool:", call["tool"], call["input"])
print(result["answer"])
print("citations:", result["check"])
