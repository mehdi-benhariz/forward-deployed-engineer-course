# Lesson 9 exercise: Bring the incident back

**Time:** under 25 minutes

**Before you start:** Docker must be running. Then `docker compose up -d --wait` and `python -m assistant.load`.

1. `git switch lesson-09`, then `python -m assistant.load`
2. In `assistant/load.py`, replace the two lines with `DELETE` by `db.execute("TRUNCATE orders, data_issues, passages")`
3. `python -m incident.run`. It uses made-up orders.
4. `python -m assistant.report --alert`

**Done when:** You can name the slow step, and say why it was slow.

**Tip:** Then put it back with `git checkout assistant/load.py`, run it again and compare. Finish with `python -m assistant.load` to remove the 600,000 extra orders.
