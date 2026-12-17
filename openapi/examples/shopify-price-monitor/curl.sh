#!/bin/sh
# export APIFY_TOKEN=... first
curl -s -X POST "https://api.apify.com/v2/acts/minvaro~shopify-price-monitor/run-sync-get-dataset-items?timeout=120" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"stores": ["https://www.allbirds.com"], "maxProductsPerStore": 20, "outputLevel": "product"}'
