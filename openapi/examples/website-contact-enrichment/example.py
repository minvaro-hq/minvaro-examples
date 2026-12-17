# pip install requests; export APIFY_TOKEN=... first
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/minvaro~website-contact-enrichment/run-sync-get-dataset-items?timeout=120",
    headers={"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"},
    json={"domains": ["apify.com", "basecamp.com"], "maxPagesPerDomain": 3},
    timeout=320,
)
resp.raise_for_status()
for row in resp.json():
    print(row)
