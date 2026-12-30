# Demo to Production

The project for the free video course **Demo to Production: build an AI integration that survives real users**.

You take one support assistant from a laptop demo to a system that is deployed, tested and monitored.

**Harbor & Pine is a fictional furniture shop.** Every customer, order, policy and ticket in `data/` is made up.

## Start here

You need Python 3.11 or newer, Git and, from Lesson 3, Docker.

```bash
git clone https://github.com/mehdi-benhariz/forward-deployed-engineer-course.git
cd forward-deployed-engineer-course
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Pick a model in `.env`:

- **Claude API:** run `ant auth login` or set `ANTHROPIC_API_KEY`. [Get the `ant` CLI](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart). This costs money per request.
- **A free model on your own machine:** follow [`local-model/README.md`](local-model/README.md). The videos use this one, so your answers should look close to mine.

Then run the demo:

```bash
python demo.py
```

When you see the assistant's first answer, you're ready for Lesson 1.

## Exercises

Lessons 1 to 10 each have an exercise, a quiz and a list of common errors. They're in lesson order, next to the branch each one uses: [`lessons/`](lessons/README.md).

## One branch per lesson

`main` holds the finished project, the same code as Lesson 9. Each lesson branch holds the finished code for that lesson and builds on the one before. Lessons 2 and 10 change documents, not code, so they have no branch.

| Lesson | Branch | What changes |
|---|---|---|
| 0. Why your AI demo will fail at work | `starter` | The starter and the demo |
| 1. Get a thin version running today | `lesson-01` | Command line, app, data and model joined up |
| 2. Find the real problem | none | `docs/templates/scope.md`, with a finished one in `docs/examples/` |
| 3. Tame messy data | `lesson-03` | Clean orders in Postgres |
| 4. Answers with sources | `lesson-04` | Passage search and checked citations |
| 5. Give the model tools with MCP | `lesson-05` | An MCP server with two read-only tools |
| 6. Prove it works | `lesson-06` | 40 test cases and a score |
| 7. Survive the security review | `lesson-07` | Read-only access, limits and an attack test |
| 8. Deploy it and roll it back | `lesson-08` | A container, a release script and a rollback |
| 9. See what broke | `lesson-09` | Traces, a report and an alert |
| 10. Hand it over and tell the story | none | `docs/templates/runbook.md` and `docs/templates/case-study.md`, with finished ones in `docs/examples/` |

```bash
git switch lesson-01                      # see the finished lesson
git diff starter lesson-01                # see only what changed
```

From Lesson 3 on, run `docker compose up -d --wait` once, and `python -m assistant.load` each time you switch branches. The tables change between lessons.

## Notes

- The sample data stops in April 2026, so the project uses a fixed "today": 20 April 2026 (`TODAY` in `.env`).
- The assistant drafts replies. It can't send, refund or delete anything. A person approves every reply.
- Language models don't always give the same answer. Yours may differ from the video.

MIT licence. See [LICENSE](LICENSE).
