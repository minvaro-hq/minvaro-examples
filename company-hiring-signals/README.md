# Company Hiring Signals

Paste company websites and get hiring intent: open jobs, new jobs in 7 and 30 days, a momentum score, top functions, seniority, locations, remote share and salary range.

Apify Store: https://apify.com/minvaro/company-hiring-signals

## Input

`companies` (required): websites, careers URLs or names. Optional: `signalKeywords` (count open roles whose title contains each word), `includeJobTitles` (up to 50 newest titles instead of 5).

Example (`input.json`):

```json
{
  "companies": [
    "figma.com",
    "notion.so",
    "linear.app"
  ],
  "signalKeywords": [
    "security",
    "data"
  ],
  "includeJobTitles": false
}
```

## Sample output item

```json
{
  "input": "figma.com",
  "company": "Figma",
  "ats": "greenhouse",
  "careersBoardUrl": "https://boards.greenhouse.io/figma",
  "isHiring": true,
  "openJobs": 153,
  "newJobsLast7Days": 12,
  "newJobsLast30Days": 41,
  "hiringMomentumScore": 92,
  "remoteShare": 0.18,
  "topFunctions": [{ "name": "Engineering", "count": 48 }, { "name": "Sales", "count": 31 }],
  "topLocations": [{ "name": "San Francisco, CA", "count": 50 }],
  "salaryRange": { "currency": "USD", "min": 120000, "max": 350000 },
  "signalKeywordMatches": [{ "keyword": "security", "openJobs": 6 }]
}
```

## Run it

- Python: `python/example.py`
- Node.js: `node/example.js`
- curl: see the root README.
