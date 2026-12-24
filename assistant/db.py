import os

import psycopg
from psycopg.rows import dict_row

import assistant.config  # noqa: F401  (loads .env)

URL = os.environ.get("DATABASE_URL", "postgresql://postgres:local-only@localhost:5433/shop")


def connect():
    return psycopg.connect(URL, row_factory=dict_row)
