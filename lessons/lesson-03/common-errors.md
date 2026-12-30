# Lesson 3: when something goes wrong

## `connection failed: connection to server at "127.0.0.1", port 5433 failed: Connection refused`

**Why:** The database isn't running.

**Fix:** Open Docker, then run `docker compose up -d --wait` in the project folder.

## `FATAL: password authentication failed for user "postgres"`

**Why:** Your `.env` has a different password from the one the database was made with.

**Fix:** Use the address in `.env.example`, or remove the line so the project's own setting is used.

## `TypeError: unsupported operand type(s) for |: 'type' and 'NoneType'`

**Why:** Your Python is older than 3.10.

**Fix:** Run `python --version`. Make the environment again with Python 3.11 or newer.
