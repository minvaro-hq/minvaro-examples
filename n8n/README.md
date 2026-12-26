# n8n templates for Minvaro tools

Three workflows built on the official, verified [Apify node](https://www.npmjs.com/package/@apify/n8n-nodes-apify) (`@apify/n8n-nodes-apify`, operation **Run actor and get dataset**, node version 1). Each one has an overview sticky note with setup steps, section notes, and a **Workflow settings** node that holds every value you need to change.

| File | What it does | Apps |
|---|---|---|
| `website-contact-enrichment-google-sheets.json` | Daily: reads rows with a `domain` and an empty `enriched_at`, runs [Website Contact & Tech Stack Enrichment](https://apify.com/minvaro/website-contact-enrichment), writes emails, phones, socials and tech stack back to the same row. | Apify, Google Sheets Since 2026-12-18 the Actor returns rows only for domains where a contact was found (the billable ones); other domains get `status` `no_result`, and the run's `RUN_SUMMARY` record says why (no public contact, unreachable, blocked). |
| `shopify-price-monitor-slack-alerts.json` | Daily: runs [Shopify Product & Price Monitor](https://apify.com/minvaro/shopify-price-monitor) in monitor mode, keeps only changes (new, price drop or increase, out of stock, back in stock, removed), logs them to Google Sheets and posts one Slack digest. | Apify, Google Sheets, Slack |
| `ats-jobs-radar-slack-digest.json` | Daily: runs [ATS Jobs Radar](https://apify.com/minvaro/ats-jobs-radar) with `onlyNewJobs`, logs new postings to Google Sheets and posts one Slack message grouped by company. | Apify, Google Sheets, Slack |
| `hiring-surge-account-scoring-slack.json` | Weekly: runs [Company Hiring Signals](https://apify.com/minvaro/company-hiring-signals) on your account list, scores each account 0 to 100 (new roles in 7 and 30 days, surge against its own weekly baseline kept in workflow static data, share of roles in your target teams, seniority), alerts only new hot accounts in one Slack message with a reason, upserts every account into a Scores sheet, and posts Apify failures to Slack. | Apify, Google Sheets, Slack |
| `../templates/hiring-spike-crm/hiring-spike-crm.n8n.json` | Weekly: reads domains from Google Sheets, runs [Company Hiring Signals](https://apify.com/minvaro/company-hiring-signals), keeps companies with 15+ open roles or 5+ new roles in 7 days, finds public website contacts with [Website Contact Enrichment](https://apify.com/minvaro/website-contact-enrichment), appends rows to Google Sheets, posts one Slack digest, optional webhook or HubSpot company. Setup and cost per 100 companies in [its README](../templates/hiring-spike-crm/README.md). | Apify, Google Sheets, Slack, HubSpot (optional) |

## Import

1. In n8n, create a workflow, open the menu and choose **Import from File** (or paste the JSON on the canvas).
2. Create credentials: **Apify API** (token from Apify Console > Settings > Integrations), **Google Sheets OAuth2**, **Slack**.
3. Open **Workflow settings** and replace the placeholders (sheet URL, tab name, stores or companies, Slack channel).
4. Run once with **Test workflow**, check the sheet and Slack, then activate.

## Behaviour to know

- Monitor state lives in your Apify account (a named key-value store per Actor), so it survives n8n restarts.
- Shopify: the first run saves a baseline and sends no alert.
- ATS: the first run returns every current opening that matches your filters.
- Each Apify run is capped with `maxTotalChargeUsd` = 1 in the Apify node. Pricing is shown on each Actor page.
- No credentials, IDs or pinned data are included.
