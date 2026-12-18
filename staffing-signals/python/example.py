"""Staffing BD signals with Minvaro on Apify: accounts with N+ engineering roles, then their roles open M+ days.

Setup:
    export APIFY_TOKEN=your_token
    python3 example.py
Optional env: COMPANIES (comma separated), MIN_ENG (20), MIN_DAYS (60), MAX_USD (budget cap per run, 0.50).
Standard library only. Uses the run-sync-get-dataset-items endpoint with maxTotalChargeUsd.
"""
import csv
import json
import os
import urllib.request
from datetime import datetime, timezone

TOKEN = os.environ["APIFY_TOKEN"]
COMPANIES = [c.strip() for c in os.environ.get("COMPANIES", "databricks,gitlab.com,supabase,clickhouse,sentry,vanta,linear.app").split(",") if c.strip()]
MIN_ENG = int(os.environ.get("MIN_ENG", "20"))
MIN_DAYS = int(os.environ.get("MIN_DAYS", "60"))
MAX_USD = os.environ.get("MAX_USD", "0.50")


def run(actor, run_input):
    """Run an Actor synchronously (up to 300 s) and return its dataset items. maxTotalChargeUsd caps the cost."""
    url = f"https://api.apify.com/v2/acts/{actor}/run-sync-get-dataset-items?maxTotalChargeUsd={MAX_USD}&clean=1"
    req = urllib.request.Request(url, data=json.dumps(run_input).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=320) as r:
        return json.loads(r.read())


# Step 1: one row per company, with open roles per keyword.
accounts = run("minvaro~company-hiring-signals", {"companies": COMPANIES, "signalKeywords": ["engineer", "developer"], "maxItems": len(COMPANIES)})
keep = []
for a in accounts:
    eng = next((m["openJobs"] for m in a.get("signalKeywordMatches") or [] if m["keyword"] == "engineer"), 0)
    if a.get("status") == "ok" and eng >= MIN_ENG:
        keep.append({"company": a.get("company"), "ats": a.get("ats"), "openJobs": a.get("openJobs"), "engineerRoles": eng,
                     "newJobsLast30Days": a.get("newJobsLast30Days"), "hiringMomentumScore": a.get("hiringMomentumScore"),
                     "careersBoardUrl": a.get("careersBoardUrl")})
print(f"{len(keep)} of {len(accounts)} companies have {MIN_ENG}+ open engineering roles")

# Step 2: open roles at those accounts; days open from postedAt (the board's first-published date).
roles = []
if keep:
    jobs = run("minvaro~ats-jobs-radar", {"companies": [k["careersBoardUrl"] for k in keep], "includeDescription": False, "maxResults": 300})
    now = datetime.now(timezone.utc)
    for j in jobs:
        if not j.get("jobId") or not j.get("postedAt"):
            continue
        days = (now - datetime.fromisoformat(j["postedAt"].replace("Z", "+00:00"))).days
        if days >= MIN_DAYS:
            roles.append({"company": j.get("company"), "title": j.get("title"), "location": j.get("location"),
                          "first_published": j["postedAt"][:10], "days_open": days, "url": j.get("url")})
    roles.sort(key=lambda r: -r["days_open"])
print(f"{len(roles)} roles open {MIN_DAYS}+ days")

for name, rows in (("accounts.csv", keep), ("roles_open_long.csv", roles)):
    if rows:
        with open(name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print("wrote", name)
