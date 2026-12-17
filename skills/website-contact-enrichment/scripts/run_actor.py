#!/usr/bin/env python3
"""Run a Minvaro Apify Actor and print its dataset rows as JSON lines.

Usage: python3 run_actor.py '<input JSON>' [--timeout 240] [--max-charge 1.00]
Needs APIFY_TOKEN in the environment (your own Apify API token). Never prints it.
Standard library only.
"""
import json, os, sys, urllib.request, urllib.error

ACTOR = "website-contact-enrichment"


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    payload = json.loads(args[0])
    timeout, max_charge = 240, None
    if "--timeout" in args:
        timeout = int(args[args.index("--timeout") + 1])
    if "--max-charge" in args:
        max_charge = args[args.index("--max-charge") + 1]
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN (https://console.apify.com/settings/integrations).")
    url = f"https://api.apify.com/v2/acts/minvaro~{ACTOR}/run-sync-get-dataset-items?timeout={timeout}"
    if max_charge:
        url += f"&maxTotalChargeUsd={max_charge}"
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout + 60) as r:
            rows = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode()[:500]}")
    for row in rows:
        print(json.dumps(row, ensure_ascii=False))


if __name__ == "__main__":
    main()
