# Lesson 5: when something goes wrong

## `ModuleNotFoundError: No module named 'mcp'`

**Why:** The command used a different Python from the one you installed the packages in.

**Fix:** Activate the environment with `source .venv/bin/activate`, then run `pip install -r requirements.txt` again.

## You changed `DATABASE_URL`, but the tools still use the old database

**Why:** The MCP library starts the server as a separate program, and doesn't pass on all of your settings.

**Fix:** Put the setting in `.env`, which the server reads for itself. From Lesson 8, the app also passes the settings it needs by name.

## `A right answer ends with "needs a person: no source given"`

**Why:** The model used the tool but forgot to name the source.

**Fix:** Nothing is broken. Check the `tool:` lines to see what it looked up.
