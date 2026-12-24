"""What happened lately?   python -m assistant.report [--hours 24] [--alert]"""
import argparse
import sys

from assistant.db import connect_as_admin

# Claude Opus 5.6 list price in dollars per million tokens, checked 24 December 2026.
PRICE_IN, PRICE_OUT = 4.00, 20.00
MAX_P95_MS, MAX_BAD_SHARE = 5000, 0.05

SUMMARY = """
SELECT count(*) AS requests,
       count(*) FILTER (WHERE outcome NOT IN ('ok', 'needs a person')) AS failed,
       count(*) FILTER (WHERE outcome = 'needs a person') AS needs_person,
       percentile_disc(0.5)  WITHIN GROUP (ORDER BY total_ms) AS p50,
       percentile_disc(0.95) WITHIN GROUP (ORDER BY total_ms) AS p95,
       avg(input_tokens * %s + output_tokens * %s) / 1e6 AS cost
FROM traces WHERE at > now() - make_interval(secs => %s)"""

SLOWEST = """SELECT id, version, outcome, total_ms, steps FROM traces
WHERE at > now() - make_interval(secs => %s) ORDER BY total_ms DESC LIMIT 3"""


def main() -> int:
    options = argparse.ArgumentParser()
    options.add_argument("--hours", type=float, default=24)
    options.add_argument("--alert", action="store_true", help="exit with an error if a limit is broken")
    args = options.parse_args()
    seconds = args.hours * 3600
    with connect_as_admin() as db:
        s = db.execute(SUMMARY, [PRICE_IN, PRICE_OUT, seconds]).fetchone()
        slowest = db.execute(SLOWEST, [seconds]).fetchall()
    if not s["requests"]:
        print("No requests in this period.")
        return 1 if args.alert else 0
    print(f"requests       {s['requests']}")
    print(f"failed         {s['failed']}")
    print(f"needs a person {s['needs_person']}")
    print(f"typical time   {s['p50'] / 1000:.1f} s")
    print(f"95% are under  {s['p95'] / 1000:.1f} s")
    print(f"cost each      ${s['cost']:.4f}  (estimate at list price)")
    for t in slowest:
        steps = ", ".join(f"{x['step']} {x['ms'] / 1000:.1f}s{' FAILED' if x['failed'] else ''}" for x in t["steps"])
        print(f"slow: #{t['id']} {t['version']} {t['outcome']} {t['total_ms'] / 1000:.1f}s = {steps}")
    alerts = []
    if s["p95"] > MAX_P95_MS:
        alerts.append(f"slow answers: 95% are under {s['p95'] / 1000:.1f} s, the limit is {MAX_P95_MS / 1000:.0f} s")
    if s["failed"] / s["requests"] > MAX_BAD_SHARE:
        alerts.append(f"failures: {s['failed']} of {s['requests']}, the limit is {MAX_BAD_SHARE:.0%}")
    for alert in alerts:
        print("ALERT", alert)
    return 1 if args.alert and alerts else 0


if __name__ == "__main__":
    sys.exit(main())
