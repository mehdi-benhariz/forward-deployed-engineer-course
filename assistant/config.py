"""Settings come from the environment, and from .env if there is one."""
import os
from datetime import date
from pathlib import Path

env_file = Path(".env")
if env_file.exists():
    for line in env_file.read_text().splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            name, value = line.split("=", 1)
            os.environ.setdefault(name.strip(), value.strip())

MODEL = os.environ.get("MODEL", "claude-opus-5-6")
TODAY = date.fromisoformat(os.environ.get("TODAY", "2026-04-20"))
