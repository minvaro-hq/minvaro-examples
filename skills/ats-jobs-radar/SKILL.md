---
name: ats-jobs-radar
description: Get open or newly posted jobs straight from company careers boards on Greenhouse, Lever, Ashby, Workable, Recruitee, SmartRecruiters and Rippling, with keyword, location, remote, salary and recency filters, using the Minvaro ATS Jobs Radar Actor on Apify. Use when the user asks which companies are hiring for a role, wants a feed of new jobs at a list of companies, needs job data for sales signals or recruiting, or wants salary data from postings.
---

# ATS jobs radar

Runs `minvaro/ats-jobs-radar` on Apify and returns one row per job, with the board URL as source.
Store page: https://apify.com/minvaro/ats-jobs-radar

## Requirements

- An Apify API token in `APIFY_TOKEN` (the user's own account; runs are billed there under the pricing on the Store page).
- Python 3 (standard library only) or curl.

## Steps

1. Collect companies as careers URLs (`jobs.lever.co/palantir`), website domains (`figma.com`) or names (`stripe`). The Actor detects the ATS.
2. Run:

```bash
python3 scripts/run_actor.py '{"companies": ["stripe", "figma.com"], "keywords": ["engineer"], "remoteOnly": true, "postedWithinDays": 14, "includeDescription": false}' --max-charge 1.00
```

3. Feed of new jobs only: run daily with `"onlyNewJobs": true` and a fixed `"monitorId"`; each run returns jobs not returned before for that watchlist.
4. Useful fields: `company`, `ats`, `title`, `department`, `location`, `country`, `remote`, `workplaceType`, `salary`, `postedAt`, `url`, `applyUrl`, `sourceUrl`. Rows with `status` `not_found` or `board_unreachable` mean the company board was not found or did not answer.

## Input options

- `companies` (array), `keywords`, `excludeKeywords`, `locations`, `remoteOnly`, `postedWithinDays` (0 = any age), `minSalary`, `includeDescription` (default true, needed for salary parsing from text), `searchInDescription`, `onlyNewJobs`, `monitorId`, `maxJobsPerCompany`, `maxResults` (cost cap).

## Notes

- Reads public ATS job board feeds; no login.
- Set `includeDescription` to false for faster, smaller runs when the description is not needed.
- OpenAPI 3.1 spec: https://minvaro-hq.github.io/api/ats-jobs-radar.openapi.json
