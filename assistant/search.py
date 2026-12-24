"""Find the passages that match a question. Postgres does the work."""
from assistant.db import connect

# OR between the words: a customer never uses every word that is in the policy.
FIND = """
SELECT source_id, heading, body
FROM passages, CAST(replace(plainto_tsquery('english', %s)::text, '&', '|') AS tsquery) AS words
WHERE search @@ words AND current
ORDER BY ts_rank(search, words) DESC
LIMIT %s"""


def search_policies(question: str, limit: int = 4) -> list[dict]:
    with connect() as db:
        return db.execute(FIND, [question, limit]).fetchall()
