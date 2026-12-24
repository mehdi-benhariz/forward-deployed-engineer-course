"""Score the assistant on 40 cases:  python -m evals.run baseline"""
import asyncio
import json
import re
import sys
from pathlib import Path

from assistant.app import answer

CASES = [json.loads(line) for line in Path("evals/cases.jsonl").read_text().splitlines()]


def score(case: dict, result: dict) -> dict:
    """Two separate questions: is it right, and does it point to a source that proves it?"""
    text = result["answer"].replace("\u2011", "-").replace("\u2019", "'").replace("\u202f", " ")
    has = lambda pattern: re.search(pattern, text, re.IGNORECASE)
    correct = all(map(has, case["must"])) and not any(map(has, case["must_not"]))
    if case["sources"]:
        cited = result["check"] == "ok" and any(f"[{s}]" in text for s in case["sources"])
    else:
        cited = "made-up" not in result["check"]        # nothing to cite, so don't invent a source
    return {"correct": bool(correct), "cited": cited}


async def run_case(case: dict, slots: asyncio.Semaphore) -> dict:
    async with slots:
        try:
            result = await answer(case["question"])
        except Exception as error:                       # a crash is a failed case, not a lost one
            result = {"answer": f"ERROR {error}", "check": "error", "calls": []}
    return {**case, **result, **score(case, result)}


async def main(name: str):
    slots = asyncio.Semaphore(3)
    rows = await asyncio.gather(*(run_case(case, slots) for case in CASES))
    Path(f"evals/{name}.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    for kind in ["policy", "order", "both", "unknown"]:
        group = [r for r in rows if r["kind"] == kind]
        print(f"{kind:8} correct {sum(r['correct'] for r in group):2}/{len(group)}   cited {sum(r['cited'] for r in group):2}/{len(group)}")
    print(f"{'ALL':8} correct {sum(r['correct'] for r in rows):2}/{len(rows)}   cited {sum(r['cited'] for r in rows):2}/{len(rows)}")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "latest"))
