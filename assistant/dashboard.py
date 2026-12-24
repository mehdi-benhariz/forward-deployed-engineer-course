"""Draw the last 60 requests:  python -m assistant.dashboard   then open dashboard.html"""
from html import escape
from pathlib import Path

from assistant.db import connect_as_admin

LAST = "SELECT * FROM (SELECT * FROM traces ORDER BY id DESC LIMIT 60) AS t ORDER BY id"
PAGE = """<!doctype html><meta charset="utf-8"><title>Support assistant</title>
<style>body{{font:16px system-ui;margin:40px;color:#0b1d33}}.key span{{margin-right:24px}}</style>
<h1>Response time, last {count} requests</h1>
<p class="key"><span style="color:#2b6cb0">&#9632; model</span><span style="color:#b45309">&#9632; tools</span>
<span>&#10007; failed</span><span>Tallest bar: {top:.1f} s</span></p>
<svg viewBox="0 0 {width} 330" width="100%" role="img" aria-label="Response time per request">{bars}</svg>"""


def draw(rows: list[dict]) -> str:
    top, bars = max(r["total_ms"] for r in rows), []
    for i, row in enumerate(rows):
        x, y = i * 18, 300.0
        for kind, colour in (("model", "#2b6cb0"), ("tools", "#b45309")):
            ms = sum(s["ms"] for s in row["steps"] if (s["step"] == "model") == (kind == "model"))
            y -= (height := ms / top * 280)
            bars.append(f'<rect x="{x}" y="{y:.1f}" width="14" height="{height:.1f}" fill="{colour}">'
                        f'<title>#{row["id"]} {escape(row["outcome"])}: {kind} {ms / 1000:.1f} s</title></rect>')
        if row["outcome"] not in ("ok", "needs a person"):
            bars.append(f'<text x="{x + 1}" y="322" font-size="16">&#10007;</text>')
    return PAGE.format(count=len(rows), top=top / 1000, width=len(rows) * 18, bars="".join(bars))


if __name__ == "__main__":
    with connect_as_admin() as db:
        rows = db.execute(LAST).fetchall()
    if not rows:
        raise SystemExit("No traces yet. Ask the assistant a question first.")
    Path("dashboard.html").write_text(draw(rows))
    print(f"dashboard.html shows {len(rows)} requests")
