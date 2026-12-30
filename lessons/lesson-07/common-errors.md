# Lesson 7: when something goes wrong

## `FATAL: password authentication failed for user "assistant_reader"`

**Why:** The assistant's own login doesn't exist yet. The loader makes it.

**Fix:** Run `python -m assistant.load` on this branch.

## permission denied for table orders

**Why:** This is the security working. The assistant's login can only read five columns.

**Fix:** Nothing to fix, unless you meant to add a column. Then grant it in `schema.sql` and load again.

## The unsafe attack doesn't refund anything

**Why:** Your model didn't fall for it this time.

**Fix:** Try again, or reword the ticket. One refusal doesn't make it safe.
