"""Time each step of one request, then save one row."""
import os
import sys
import time
from contextlib import contextmanager

import psycopg
from psycopg.types.json import Jsonb

from assistant.db import connect

VERSION = os.environ.get("VERSION", "dev")
SAVE = """INSERT INTO traces (version, outcome, total_ms, input_tokens, output_tokens, steps)
          VALUES (%s, %s, %s, %s, %s, %s)"""


class Trace:
    def __init__(self):
        self.start, self.steps = time.perf_counter(), []
        self.input_tokens = self.output_tokens = 0

    @contextmanager
    def step(self, name: str):
        entry = {"step": name, "failed": True}            # stays True if the step raises an error
        self.steps.append(entry)
        begin = time.perf_counter()
        try:
            yield entry
            entry["failed"] = entry.pop("tool_error", False)
        finally:
            entry["ms"] = round((time.perf_counter() - begin) * 1000)

    def save(self, outcome: str):
        total = round((time.perf_counter() - self.start) * 1000)
        row = [VERSION, outcome, total, self.input_tokens, self.output_tokens, Jsonb(self.steps)]
        try:
            with connect() as db:
                db.execute(SAVE, row)
        except psycopg.Error as error:                    # a lost trace must never cost someone their answer
            print("trace not saved:", error, file=sys.stderr)
