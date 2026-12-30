# Lesson 9: when something goes wrong

## `psycopg.errors.UndefinedTable: relation "traces" does not exist`

**Why:** The new table hasn't been made yet.

**Fix:** Run `python -m assistant.load` on this branch.

## No requests in this period.

**Why:** Nobody has asked anything in the last 24 hours.

**Fix:** Ask a question first, or look further back with `--hours 72`.

## The report still shows the slow answers after the fix

**Why:** It covers the last 24 hours, so it includes the earlier run.

**Fix:** Use a shorter period, such as `--hours 0.05` for the last three minutes.
