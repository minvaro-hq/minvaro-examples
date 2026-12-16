"""Run Minvaro Brand Name & Domain Finder on Apify and print the results.

Setup:
    pip install apify-client
    export APIFY_TOKEN=your_token
    python example.py
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "keywords": [
        "data",
        "mine",
        "value"
    ],
    "nameStyle": "invented",
    "maxGeneratedNames": 20,
    "tlds": [
        "com",
        "io",
        "ai"
    ],
    "onlyAvailable": True
}

# Starts the Actor and waits for the run to finish.
run = client.actor("minvaro/brand-name-domain-finder").call(run_input=run_input)
print(f"Run {run['id']} finished with status {run['status']}")

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print({k: item.get(k) for k in ["domain", "status", "method", "nameScore"]})
