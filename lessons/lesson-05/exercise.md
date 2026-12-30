# Lesson 5 exercise: Break a description

**Time:** under 25 minutes

**Before you start:** Docker must be running. Then `docker compose up -d --wait` and `python -m assistant.load`.

1. `git switch lesson-05`, then `python -m assistant.load`
2. Ask five questions, and note which tools were called.
3. In `shop_server.py`, change one tool's description to something vague, like `Gets things.`
4. Ask the same five again.

**Done when:** You've written down what changed, and put the good description back.

**Tip:** Nothing changed? That's a result too. The tool's name still helps the model. Make the name vague as well, and try again.
