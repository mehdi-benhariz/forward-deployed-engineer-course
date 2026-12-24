"""Ask the running service real questions. If an answer is wrong, the release is wrong."""
import json
import sys
import urllib.request

URL = "http://127.0.0.1:8000"
CHECKS = [("What is the status of order 1042?", "get_order", "delivered"),
          ("How long do customers have to return a sofa?", "search_policies", "30")]


def call(path, body=None):
    request = urllib.request.Request(URL + path, json.dumps(body).encode() if body else None)
    return json.load(urllib.request.urlopen(request, timeout=120))


def main(version):
    health = call("/health")
    print("  health", health)
    ok = health["version"] == version
    for question, tool, expected in CHECKS:
        result = call("/ask", {"question": question})
        passed = expected in result["answer"].lower() and tool in [c["tool"] for c in result["calls"]]
        print("  pass" if passed else "  FAIL", question, "->", result["answer"][:90])
        ok = ok and passed
    return ok


if __name__ == "__main__":
    try:
        sys.exit(0 if main(sys.argv[1]) else 1)
    except OSError as error:
        sys.exit(f"  FAIL {error}")
