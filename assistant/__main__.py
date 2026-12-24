"""Run it:  python -m assistant "Can I return order 1012?" """
import sys

from assistant.app import answer

if len(sys.argv) != 2:
    sys.exit('Usage: python -m assistant "your question"')
print(answer(sys.argv[1]))
