# Minvaro actions for Pipedream (source)

Two Pipedream actions that run Minvaro tools on your connected **Apify** account:

- `minvaro-company-hiring-signals.mjs`: company websites in, open jobs, new jobs in 7 and 30 days, momentum score out.
- `minvaro-ats-jobs.mjs`: open jobs from Greenhouse, Lever, Ashby, Workable, Recruitee and SmartRecruiters boards.

## Use them today

1. Install the Pipedream CLI and log in (`pd login`).
2. `pd publish minvaro-company-hiring-signals.mjs` (and the other file). They appear under **My Actions** in the workflow builder.
3. Connect your Apify account when the step asks for it. Each run passes `maxTotalChargeUsd` so it never costs more than you set.

No code at all: the official Apify app on Pipedream ("Run Actor") with Actor `minvaro/company-hiring-signals` gives the same result.

Prices per result: https://apify.com/minvaro . License: MIT.
