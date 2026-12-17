#!/bin/sh
# export APIFY_TOKEN=... first
curl -s -X POST "https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items?timeout=120" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies": ["stripe", "jobs.ashbyhq.com/ramp"], "keywords": ["engineer"], "maxJobsPerCompany": 20}'
