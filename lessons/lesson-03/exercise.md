# Lesson 3 exercise: Load a bad row on purpose

**Time:** under 20 minutes

**Before you start:** Docker must be running. In the starter project, with your environment active and a model set in `.env` (see the repo's README).

1. `git switch lesson-03`
2. `docker compose up -d --wait`, then `python -m assistant.load`. Note the counts.
3. Add a row to `data/orders.csv` with a new order number and a date written as `April third`.
4. Load it again.

**Done when:** Your row is on the list with a clear reason, and the counts still add up.

**Tip:** Undo your change with `git checkout data/orders.csv`.
