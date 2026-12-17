# pip install requests; export APIFY_TOKEN=... first
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items?timeout=120",
    headers={"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"},
    json={"companies": ["stripe", "jobs.ashbyhq.com/ramp"], "keywords": ["engineer"], "maxJobsPerCompany": 20},
    timeout=320,
)
resp.raise_for_status()
for row in resp.json():
    print(row)
