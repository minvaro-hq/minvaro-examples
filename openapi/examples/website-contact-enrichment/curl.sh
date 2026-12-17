#!/bin/sh
# export APIFY_TOKEN=... first
curl -s -X POST "https://api.apify.com/v2/acts/minvaro~website-contact-enrichment/run-sync-get-dataset-items?timeout=120" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domains": ["apify.com", "basecamp.com"], "maxPagesPerDomain": 3}'
