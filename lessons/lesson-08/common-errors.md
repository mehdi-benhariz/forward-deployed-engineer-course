# Lesson 8: when something goes wrong

## The smoke test fails on v1, and the app can't reach your local model

**Why:** Inside a container, `localhost` means the container itself.

**Fix:** Set `APP_MODEL_URL=http://host.docker.internal:11434` in `.env`.

## A change you made isn't in the release

**Why:** An image with that version number already exists, and the script reused it.

**Fix:** Pick a new number. Never change what a number means.

## `no configuration file provided: not found`

**Why:** You ran the command outside the project folder.

**Fix:** Go to the folder that holds `compose.yaml`.
