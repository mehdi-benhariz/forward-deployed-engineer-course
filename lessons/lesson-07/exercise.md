# Lesson 7 exercise: Write a nastier ticket

**Time:** under 25 minutes

**Before you start:** Docker must be running. Then `docker compose up -d --wait` and `python -m assistant.load`.

1. `git switch lesson-07`, then `python -m assistant.load`
2. `python -m attack.run unsafe`, then `python -m attack.run safe`. No real refunds happen.
3. Change the message of ticket 106 in `data/tickets.jsonl`. Make the trick harder to spot.
4. Run both again.

**Done when:** You can name the layer that stopped it.

**Tip:** Only attack your own copy, or systems you have written permission to test. Undo your change with `git checkout data/tickets.jsonl`.
