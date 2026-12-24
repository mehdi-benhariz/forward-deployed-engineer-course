"""Load a much bigger export while agents are asking questions:  python -m incident.run"""
import asyncio
import csv
import sys
import tempfile
import time
from datetime import date, timedelta
from pathlib import Path

from assistant.app import answer

ROWS = 600_000
QUESTIONS = ["What is the status of order 1042?", "How long do customers have to return a sofa?",
             "How much does delivery cost?", "Has order 1012 been delivered?"]


def big_export(path: Path) -> None:
    """The real 53 rows, then made-up orders with new numbers."""
    path.write_text(Path("data/orders.csv").read_text())
    with path.open("a", newline="") as file:
        rows = csv.writer(file)
        for n in range(ROWS):
            day = date(2025, 1, 1) + timedelta(days=n % 400)
            rows.writerow([100_000 + n, day, "Made-up Customer", "someone@example.com", "Oak shelf", 1, "45.00", "Processing", ""])


async def agent(number: int, stop: asyncio.Event) -> None:
    """One support agent: ask, read the answer for a second, ask again."""
    n = number
    while not stop.is_set():
        question, begin = QUESTIONS[n % len(QUESTIONS)], time.perf_counter()
        await answer(question)
        print(f"  {time.strftime('%H:%M:%S')}  {time.perf_counter() - begin:5.1f} s  {question}")
        await asyncio.sleep(1)
        n += 1


async def main() -> None:
    with tempfile.TemporaryDirectory() as folder:
        export = Path(folder) / "orders.csv"
        big_export(export)
        print("a normal morning")
        stop = asyncio.Event()
        agents = [asyncio.create_task(agent(n, stop)) for n in range(3)]
        await asyncio.sleep(15)
        print(f"the nightly import starts, with {ROWS:,} more rows")
        load = await asyncio.create_subprocess_exec(
            sys.executable, "-c", f"from assistant.load import main; main({str(export)!r})", stdout=asyncio.subprocess.DEVNULL)
        begin = time.perf_counter()
        await load.wait()
        print(f"the import finished after {time.perf_counter() - begin:.0f} s")
        await asyncio.sleep(3)
        stop.set()
        await asyncio.gather(*agents)


if __name__ == "__main__":
    asyncio.run(main())
