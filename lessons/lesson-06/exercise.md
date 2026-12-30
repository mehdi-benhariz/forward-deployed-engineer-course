# Lesson 6 exercise: Score your own questions

**Time:** under 30 minutes

**Before you start:** Docker must be running. Then `docker compose up -d --wait` and `python -m assistant.load`.

1. `git switch lesson-06`, then `python -m assistant.load`
2. Add ten lines to `evals/cases.jsonl`. Copy a line, give it a new `id`, and change the rest. Two must have no answer.
3. `python -m evals.run mine`
4. Write down both scores.

**Done when:** You've written down a score before changing any code.

**Tip:** The 40 cases take a minute or two on a laptop with the local model. With Claude, each run costs money.
