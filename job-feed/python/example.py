"""Job feed with Minvaro ATS Jobs Radar on Apify: only new jobs since the last run, one normalized JSON per line.

Setup:
    export APIFY_TOKEN=your_token
    python3 example.py
Optional env: COMPANIES (comma separated), MONITOR_ID (job-feed-main), MAX_USD (budget cap per run, 1),
INGEST_URL and INGEST_TOKEN to POST each job to your job board.
Standard library only. Uses the run-sync-get-dataset-items endpoint with maxTotalChargeUsd.
"""
import json
import os
import urllib.request

TOKEN = os.environ["APIFY_TOKEN"]
COMPANIES = [c.strip() for c in os.environ.get(
    "COMPANIES", "greenhouse:stripe,greenhouse:figma,lever:palantir,ashby:ramp,apply.workable.com/huggingface,careers.smartrecruiters.com/Wise").split(",") if c.strip()]
MONITOR_ID = os.environ.get("MONITOR_ID", "job-feed-main")
MAX_USD = os.environ.get("MAX_USD", "1")
INGEST_URL = os.environ.get("INGEST_URL")


def post(url, body, headers):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST", headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=320) as r:
        return json.loads(r.read() or b"null")


run_input = {"companies": COMPANIES, "onlyNewJobs": True, "monitorId": MONITOR_ID, "includeDescription": False,
             "maxJobsPerCompany": 2000, "maxResults": 600}
# maxTotalChargeUsd stops the run cleanly at the cap; a run with no new jobs charges nothing.
items = post(f"https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items?maxTotalChargeUsd={MAX_USD}&clean=1",
             run_input, {"Authorization": f"Bearer {TOKEN}"})

jobs = []
for j in items:
    if not j.get("jobId"):
        continue  # status rows (for example an unsupported board) are free and carry no job
    s = j.get("salary") or {}
    jobs.append({"id": f"{j['ats']}:{j.get('companySlug') or j.get('company')}:{j['jobId']}", "ats": j["ats"], "company": j.get("company"),
                 "title": j.get("title"), "department": j.get("department") or j.get("team"), "location": j.get("location"),
                 "remote": j.get("remote") is True, "salary_min": s.get("min"), "salary_max": s.get("max"), "salary_currency": s.get("currency"),
                 "posted_at": j.get("postedAt"), "url": j.get("url"), "apply_url": j.get("applyUrl") or j.get("url")})

with open("jobs.jsonl", "w") as f:
    for job in jobs:
        f.write(json.dumps(job) + "\n")
print(f"{len(jobs)} new jobs written to jobs.jsonl (monitorId {MONITOR_ID})")

if INGEST_URL:
    auth = {"Authorization": f"Bearer {os.environ['INGEST_TOKEN']}"} if os.environ.get("INGEST_TOKEN") else {}
    for job in jobs:
        post(INGEST_URL, job, auth)  # upsert on your side by id
    print(f"posted {len(jobs)} jobs to {INGEST_URL}")
