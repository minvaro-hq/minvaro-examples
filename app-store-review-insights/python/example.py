"""Run Minvaro App Store Review Insights on Apify and print the results.

Setup:
    pip install apify-client
    export APIFY_TOKEN=your_token
    python example.py
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "apps": [
        "https://apps.apple.com/us/app/notion-notes-tasks-ai/id1232780281"
    ],
    "countries": [
        "us",
        "gb"
    ],
    "maxReviewsPerCountry": 100,
    "outputReviews": False,
    "insightReport": True
}

# Starts the Actor and waits for the run to finish.
run = client.actor("minvaro/app-store-review-insights").call(run_input=run_input)
print(f"Run {run['id']} finished with status {run['status']}")

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print({k: item.get(k) for k in ["type", "appName", "reviewsAnalyzed", "averageRecentRating", "topComplaintTerms"]})
