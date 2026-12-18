# Job feed: fresh ATS jobs for job boards and aggregators

[ATS Jobs Radar](https://apify.com/minvaro/ats-jobs-radar) (`minvaro/ats-jobs-radar`) reads employers' own job boards on Greenhouse, Lever (US and EU), Ashby, Workable, Recruitee, SmartRecruiters and Rippling and returns one JSON schema: `ats, company, jobId, title, department, location, remote, salary, postedAt, url, applyUrl` (+ `description`). With `onlyNewJobs` and a fixed `monitorId`, each scheduled run returns only jobs not returned before. USD 0.0015 per job (USD 1.50 per 1,000); a run with no new jobs charges nothing.

Guide with a real sample CSV: [minvaro-hq.github.io/solutions/job-feed](https://minvaro-hq.github.io/solutions/job-feed/). Example tasks: [job-feed-new-greenhouse-jobs-24h](https://apify.com/minvaro/ats-jobs-radar/examples/job-feed-new-greenhouse-jobs-24h), [job-feed-multi-ats-daily-new-jobs](https://apify.com/minvaro/ats-jobs-radar/examples/job-feed-multi-ats-daily-new-jobs).

| File | What it does |
|---|---|
| `python/example.py` | Monitor-mode run with a budget cap; writes `jobs.jsonl` (one normalized job per line) and optionally POSTs each job to `INGEST_URL`. Standard library only. |
| `node/example.js` | Same in Node 18+ (built-in `fetch`). |
| `n8n-workflow.json` | Daily: monitor run, normalize, POST each job to your ingest URL (batched), Slack on error. Official Apify node, cap 2 USD. |
| `make-blueprint.json` | Run the Actor, get items, HTTP POST each job to your endpoint. Cap 2 USD. |
| `input.json` | Monitor-mode input. |

## Run the scripts

```bash
export APIFY_TOKEN=your_token
python3 python/example.py        # or: node node/example.js
# Optional: COMPANIES="greenhouse:stripe,lever:palantir" MONITOR_ID=my-feed MAX_USD=1 INGEST_URL=https://your.site/ingest
```

## Make, step by step

1. Make > Create scenario > **...** > **Import Blueprint** > `make-blueprint.json`.
2. Create the Apify connection; in module 1 edit companies and `monitorId`; in module 3 set your ingest URL and token.
3. Run once (full snapshot), then schedule daily. Make has no public blueprint schema; check each module after import.

## Schedule plus webhook without n8n or Make

Save the input as an Apify task, add a Schedule (Console > Schedules, cron `0 6 * * *`, keep the maximum cost per run), and add a webhook on `ACTOR.RUN.SUCCEEDED` to your endpoint; read `resource.defaultDatasetId` and fetch `https://api.apify.com/v2/datasets/{id}/items?clean=1&format=json`.

## Limits

Workday, iCIMS, Taleo, custom career sites, LinkedIn and Indeed are not read yet (status row, not billed). It reads the companies you list; it is not an index of every employer. No closed-job event: run a full snapshot periodically to expire jobs. Salary only when published; `postedAt` empty on Rippling. Job content belongs to the employers; link back with `url` or `applyUrl`.
