# n8n-nodes-minvaro (community node, source)

An n8n community node with three operations on your own Apify account:

- **Get Company Hiring Signals**: company websites in, open jobs, new jobs in 7 and 30 days, momentum score, top functions out.
- **Get Open Jobs (ATS)**: every open job from Greenhouse, Lever, Ashby, Workable, Recruitee and SmartRecruiters boards, with a new-jobs-only monitor mode.
- **Check Domain Availability**: bulk availability via registry RDAP with DNS fallback.

Each call runs the matching Minvaro Actor with Apify's synchronous endpoint and returns one n8n item per result. `Max Charge per Run (USD)` is passed as `maxTotalChargeUsd`, so a run never costs more than you set.

## Status

Source only. The package is not on npm yet, so it is not installable by name in n8n today. Until then, use the official **Apify** node in n8n with Actor `minvaro/company-hiring-signals` (templates in [../../n8n](../../n8n)).

## Build and try locally (self-hosted n8n)

```bash
npm install
npm run build
npm link
cd ~/.n8n/custom && npm link n8n-nodes-minvaro   # then restart n8n
```

Credential: **Minvaro (Apify API token)**. Create a [scoped token](https://docs.apify.com/account/api-tokens/limited-permissions) with Run on the minvaro Actors. Prices per result are on each tool's [Apify Store page](https://apify.com/minvaro?utm_source=github&utm_medium=n8n-node&utm_campaign=community-node).

License: MIT.
