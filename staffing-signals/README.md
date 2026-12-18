# Staffing and recruiting BD signals

Two questions, answered from each company's own public job board:

1. **Which target accounts have 20 or more open engineering roles?** [Company Hiring Signals](https://apify.com/minvaro/company-hiring-signals) (`minvaro/company-hiring-signals`, USD 0.01 per company) counts open roles per `signalKeywords` word.
2. **Which of their roles have stayed open 60+ days?** [ATS Jobs Radar](https://apify.com/minvaro/ats-jobs-radar) (`minvaro/ats-jobs-radar`, USD 0.0015 per job) returns `postedAt`, the board's first-published date; days open = today minus `postedAt`.

Guide with real sample CSVs: [minvaro-hq.github.io/solutions/staffing-signals](https://minvaro-hq.github.io/solutions/staffing-signals/). Example tasks: [staffing-engineering-role-count](https://apify.com/minvaro/company-hiring-signals/examples/staffing-engineering-role-count), [staffing-oldest-open-roles](https://apify.com/minvaro/ats-jobs-radar/examples/staffing-oldest-open-roles).

| File | What it does |
|---|---|
| `python/example.py` | Both steps with only the standard library; writes `accounts.csv` and `roles_open_long.csv`. Each run capped with `maxTotalChargeUsd`. |
| `node/example.js` | Same in Node 18+ (built-in `fetch`). |
| `n8n-workflow.json` | Weekly: accounts to Google Sheets, their roles open M+ days to Sheets and one Slack digest. Official Apify node, caps 1 and 2 USD. |
| `make-blueprint.json` | Run Company Hiring Signals, get items, add a Google Sheets row for each account with 20+ engineering roles. Cap 1 USD. |
| `input.json` | Step 1 input. |

## Run the scripts

```bash
export APIFY_TOKEN=your_token          # Apify Console > Settings > API & Integrations
python3 python/example.py              # or: node node/example.js
# Optional: COMPANIES="databricks,gitlab.com" MIN_ENG=20 MIN_DAYS=60 MAX_USD=0.50
```

## Make, step by step

1. Make > Create scenario > **...** > **Import Blueprint** > `make-blueprint.json`.
2. Create the Apify and Google connections, pick the spreadsheet; the sheet tab `Accounts` needs headers `run_date, company, ats, openJobs, engineerRoles, newJobsLast30Days, hiringMomentumScore, careersBoardUrl`.
3. Edit the input of module 1 (your companies). The filter between modules 2 and 3 keeps `status = ok` and the first keyword count >= 20 (`get(signalKeywordMatches; "1.openJobs")`, so keep `engineer` as the first keyword).
4. For roles open long, add a second scenario: Apify **Run an Actor** on `minvaro/ats-jobs-radar` with the qualifying board URLs, then a filter `{{dateDifference(now; 2.postedAt; "days")}} >= 60`. Make has no public blueprint schema; check each module after import.

## Limits

Greenhouse, Lever, Ashby, Workable, Recruitee, SmartRecruiters and Rippling only. Workday, iCIMS, Taleo and custom sites are not read yet (status row, not billed). "Engineering roles" = titles containing your keyword. Reposted roles reset `postedAt`; Rippling gives no date. No closed-job event, no history archive, no contact data.
