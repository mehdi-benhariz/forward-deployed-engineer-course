"""The assistant as a small web service:  uvicorn assistant.web:app"""
import os

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

from assistant.app import answer
from assistant.db import connect

VERSION = os.environ.get("VERSION", "dev")


def health(request: Request) -> JSONResponse:
    """Am I running, and can I reach the database? This says nothing about the answers."""
    with connect() as db:
        db.execute("SELECT 1 FROM passages LIMIT 1")
    return JSONResponse({"status": "ok", "version": VERSION})


async def ask(request: Request) -> JSONResponse:
    try:
        question = (await request.json())["question"]
        return JSONResponse({"version": VERSION, **await answer(question)})
    except (ValueError, KeyError, TypeError) as error:                # the caller's mistake
        return JSONResponse({"error": f"Send JSON with a short question. {error}"}, status_code=400)


app = Starlette(routes=[Route("/health", health), Route("/ask", ask, methods=["POST"])])
