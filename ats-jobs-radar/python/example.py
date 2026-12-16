"""Run Minvaro ATS Jobs Radar on Apify and print the results.

Setup:
    pip install apify-client
    export APIFY_TOKEN=your_token
    python example.py
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "companies": [
        "stripe",
        "figma.com",
        "jobs.ashbyhq.com/ramp"
    ],
    "keywords": [
        "engineer"
    ],
    "remoteOnly": False,
    "postedWithinDays": 30,
    "includeDescription": False,
    "maxResults": 50
}

# Starts the Actor and waits for the run to finish.
run = client.actor("minvaro/ats-jobs-radar").call(run_input=run_input)
print(f"Run {run['id']} finished with status {run['status']}")

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print({k: item.get(k) for k in ["company", "title", "location", "remote", "postedAt", "url"]})
