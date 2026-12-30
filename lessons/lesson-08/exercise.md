# Lesson 8 exercise: Break a release on purpose

**Time:** under 25 minutes

**Before you start:** Docker must be running. For the local model in a container, also set `APP_MODEL_URL=http://host.docker.internal:11434` in `.env`.

1. `git switch lesson-08`, then `python -m assistant.load`
2. `./release.sh v1`. The first build takes a few minutes.
3. `git apply docs/bad-release.patch`, then `./release.sh v2`
4. Undo the bad change with `git checkout assistant`

**Done when:** Version 1 comes back without your help.

**Tip:** Use a new version number for each release. The script reuses an image that already exists, so a second `v2` won't contain your new code.
