# ATS Jobs Radar

Every open job from company career sites on Greenhouse, Lever, Ashby, Workable, Recruitee and SmartRecruiters, with salary, remote and date filters and a new-jobs-only monitor mode.

Apify Store: https://apify.com/minvaro/ats-jobs-radar

## Input

`companies` (required): careers URLs, company websites, slugs or `ats:slug`. Optional filters: `keywords`, `excludeKeywords`, `locations`, `remoteOnly`, `postedWithinDays`, `minSalary`, `includeDescription`, `searchInDescription`, `onlyNewJobs` + `monitorId`, `maxJobsPerCompany`, `maxResults`.

Example (`input.json`):

```json
{
  "companies": [
    "stripe",
    "figma.com",
    "jobs.ashbyhq.com/ramp"
  ],
  "keywords": [
    "engineer"
  ],
  "remoteOnly": false,
  "postedWithinDays": 30,
  "includeDescription": false,
  "maxResults": 50
}
```

## Sample output item

```json
{
  "ats": "ashby",
  "company": "ramp",
  "jobId": "34413f8d-26bf-4bbc-8ade-eb309a0e2245",
  "title": "Software Engineer, Security, Cloud",
  "department": "Engineering",
  "team": "Backend",
  "employmentType": "FullTime",
  "location": "New York, NY (HQ); Remote (Canada); Remote (US)",
  "remote": true,
  "workplaceType": "Hybrid",
  "salary": { "min": 211400, "max": 290600, "currency": "USD", "text": "$211.4K - $290.6K, Offers Equity" },
  "postedAt": "2026-04-07T17:12:00Z",
  "url": "https://jobs.ashbyhq.com/ramp/34413f8d-...",
  "applyUrl": "https://jobs.ashbyhq.com/ramp/34413f8d-.../application",
  "description": "Plain-text description..."
}
```

## Run it

- Python: `python/example.py`
- Node.js: `node/example.js`
- curl: see the root README.
