"""Two logins. The loader can write. The assistant can only read."""
import os

import psycopg
from psycopg.rows import dict_row

import assistant.config  # noqa: F401  (loads .env)

ADMIN_URL = os.environ.get("ADMIN_DATABASE_URL", "postgresql://postgres:local-only@localhost:5433/shop")
READER_URL = os.environ.get("DATABASE_URL", "postgresql://assistant_reader:reader-local-only@localhost:5433/shop")


def connect():
    return psycopg.connect(READER_URL, row_factory=dict_row)


def connect_as_admin():
    return psycopg.connect(ADMIN_URL, row_factory=dict_row)
