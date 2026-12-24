# Runbook: Harbor & Pine support assistant

*A finished example. The commands work on the `lesson-09` branch.*

**What it does, in one sentence:** It finds the policy, checks the order and drafts a reply for a support agent to approve.
**Owner and backup:** ____________ and ____________
**If it's down, the team can still:** search `data/policies/` and the order export by hand.

## Is it healthy?
| Check | Command | Good looks like |
|---|---|---|
| It's running | `curl localhost:8000/health` | `"status": "ok"` and the version you expect |
| It answers correctly | `python3 smoke.py "$(cat .live)"` | Two lines that say `pass` |
| Last 24 hours | `python -m assistant.report --alert` | No line that starts with `ALERT` |

The first check isn't enough. A release once passed it while telling agents that delivered orders were cancelled.

## When something breaks
| You see | Likely cause | Do this |
|---|---|---|
| `ALERT failures`, steps marked `FAILED` | A tool can't read the database | Roll back, then read `docker compose logs app` |
| `ALERT slow answers`, long `get_order` or `search_policies` steps | Something is locking the tables | Check whether an import is running. It must use `DELETE`, not `TRUNCATE` |
| `ALERT slow answers`, long `model` steps | The model provider is slow | Check its status page. Nothing to fix here |
| `needs a person: made-up source` | The model cited something no tool returned | Don't send the draft. Add the question to `evals/cases.jsonl` |
| An order or policy is missing | It didn't load | Run the import again and read its "needs a person" list |

## Release and roll back
```bash
./release.sh v4        # builds, starts, tests, and goes back by itself if a test fails
./release.sh v3        # roll back by hand: name any older version
```

## Routine jobs
`python -m assistant.load` after each new export. It worked if "orders stored" equals rows read, minus exact copies, minus any row that couldn't be used.

## Switch it off
```bash
docker compose stop app
```
