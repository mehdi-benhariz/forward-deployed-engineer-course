# Lesson 4: when something goes wrong

## `psycopg.errors.UndefinedTable: relation "passages" does not exist`

**Why:** The database is running, but nothing has been loaded.

**Fix:** Run `python -m assistant.load`. Do this each time you switch to a new lesson's branch.

## `connection failed: connection to server at "127.0.0.1", port 5433 failed: Connection refused`

**Why:** The database isn't running.

**Fix:** Open Docker, then run `docker compose up -d --wait` in the project folder.

## `citations: needs a person: no source given`

**Why:** This isn't a crash. The model answered without naming a source.

**Fix:** Leave it. The check is doing its job. Small models do this often, and Lesson 6 measures it.
