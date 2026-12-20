# OpenAPI specs and copy-paste examples

OpenAPI 3.1 specs for calling Minvaro tools through the Apify API endpoint `run-sync-get-dataset-items` (one POST runs the Actor and returns the rows). Auth: your own Apify API token as `Authorization: Bearer $APIFY_TOKEN`. Runs are billed to your Apify account under the pricing on each Store page; each tool charges per delivered result (see the pricing line in the main README) and `maxTotalChargeUsd` caps a run's spend.

Apify also serves an auto-generated OpenAPI 3.0 file per Actor at `https://api.apify.com/v2/acts/minvaro~<tool>/builds/default/openapi.json` (input schema only). These files add Bearer auth, run options (timeout, maxTotalChargeUsd, format) and the output row schema.

Web version: https://minvaro-hq.github.io/api/

| Tool | Spec | Examples | Status |
|---|---|---|---|
| Website Contact & Tech Stack Enrichment | [website-contact-enrichment.openapi.json](website-contact-enrichment.openapi.json) | [curl](examples/website-contact-enrichment/curl.sh), [Python](examples/website-contact-enrichment/example.py), [JavaScript](examples/website-contact-enrichment/example.mjs) | available from 2026-12-17 |
| Shopify Product & Price Monitor | [shopify-price-monitor.openapi.json](shopify-price-monitor.openapi.json) | [curl](examples/shopify-price-monitor/curl.sh), [Python](examples/shopify-price-monitor/example.py), [JavaScript](examples/shopify-price-monitor/example.mjs) | available from 2026-12-17 |
| ATS Jobs Radar | [ats-jobs-radar.openapi.json](ats-jobs-radar.openapi.json) | [curl](examples/ats-jobs-radar/curl.sh), [Python](examples/ats-jobs-radar/example.py), [JavaScript](examples/ats-jobs-radar/example.mjs) | public |

Sync calls return HTTP 408 after 300 seconds; for large inputs use `POST /v2/acts/minvaro~<tool>/runs`.

## Website Contact & Tech Stack Enrichment

Enrich company domains with public emails (with source page), phones, social profiles and tech stack.

```bash
curl -s -X POST "https://api.apify.com/v2/acts/minvaro~website-contact-enrichment/run-sync-get-dataset-items?timeout=120" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domains": ["apify.com", "basecamp.com"], "maxPagesPerDomain": 3}'
```

```python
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
```

```javascript
const res = await fetch("https://api.apify.com/v2/acts/minvaro~website-contact-enrichment/run-sync-get-dataset-items?timeout=120", {
  method: "POST",
  headers: { Authorization: `Bearer ${process.env.APIFY_TOKEN}`, "Content-Type": "application/json" },
  body: JSON.stringify({"domains": ["apify.com", "basecamp.com"], "maxPagesPerDomain": 3}),
});
if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
const rows = await res.json();
console.log(rows.length, rows[0]);
```

## Shopify Product & Price Monitor

Products, variants, prices, discounts and stock of any Shopify store, or only what changed since the last run.

```bash
curl -s -X POST "https://api.apify.com/v2/acts/minvaro~shopify-price-monitor/run-sync-get-dataset-items?timeout=120" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"stores": ["https://www.allbirds.com"], "maxProductsPerStore": 20, "outputLevel": "product"}'
```

```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/minvaro~shopify-price-monitor/run-sync-get-dataset-items?timeout=120",
    headers={"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"},
    json={"stores": ["https://www.allbirds.com"], "maxProductsPerStore": 20, "outputLevel": "product"},
    timeout=320,
)
resp.raise_for_status()
for row in resp.json():
    print(row)
```

```javascript
const res = await fetch("https://api.apify.com/v2/acts/minvaro~shopify-price-monitor/run-sync-get-dataset-items?timeout=120", {
  method: "POST",
  headers: { Authorization: `Bearer ${process.env.APIFY_TOKEN}`, "Content-Type": "application/json" },
  body: JSON.stringify({"stores": ["https://www.allbirds.com"], "maxProductsPerStore": 20, "outputLevel": "product"}),
});
if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
const rows = await res.json();
console.log(rows.length, rows[0]);
```

## ATS Jobs Radar

Open jobs from company career boards (Greenhouse, Lever, Ashby, Workable, Recruitee, SmartRecruiters, Rippling), with a new-jobs-only monitor.

```bash
curl -s -X POST "https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items?timeout=120" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies": ["stripe", "jobs.ashbyhq.com/ramp"], "keywords": ["engineer"], "maxJobsPerCompany": 20}'
```

```python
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
```

```javascript
const res = await fetch("https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items?timeout=120", {
  method: "POST",
  headers: { Authorization: `Bearer ${process.env.APIFY_TOKEN}`, "Content-Type": "application/json" },
  body: JSON.stringify({"companies": ["stripe", "jobs.ashbyhq.com/ramp"], "keywords": ["engineer"], "maxJobsPerCompany": 20}),
});
if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
const rows = await res.json();
console.log(rows.length, rows[0]);
```
