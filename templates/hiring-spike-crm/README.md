# Hiring spike to CRM alert (n8n and Make)

Every week this workflow checks the public job boards of the companies on your list, keeps the ones that are hiring hard, and sends the result to Google Sheets, Slack and (optionally) your CRM or any webhook. It runs end to end with one public Actor, [Company Hiring Signals](https://apify.com/minvaro/company-hiring-signals). Adding public website contacts is an optional step, off by default, available from mid January 2027.

Use it to reach companies with budget before your competitors do: a company that adds 5 roles in a week or keeps 15+ roles open is spending, and usually needs help (recruiters, agencies, tools, contractors).

| File | What it is |
|---|---|
| `hiring-spike-crm.n8n.json` | n8n workflow (official Apify node `@apify/n8n-nodes-apify`, operation *Run actor and get dataset*), 19 nodes plus sticky notes |
| `hiring-spike-crm.make-blueprint.json` | Make scenario blueprint with the same flow (official Apify app, Google Sheets, Slack, optional HTTP webhook) |

## How it works

1. **Schedule**: Monday 8:00 (n8n). In Make, set the schedule after import.
2. **Your list**: reads the `domain` column of a `Domains` tab in Google Sheets (acme.com or https://acme.com; duplicates and blanks skipped).
3. **Hiring signals**: one run of [Company Hiring Signals](https://apify.com/minvaro/company-hiring-signals) for the whole list. It finds each company's public board (Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee, Rippling) and returns open roles, roles added in 7 and 30 days, momentum score, top teams and keyword matches.
4. **Spike rule**: keeps companies with `minOpenRoles` (default 15) or more open roles, or `minNewRoles7d` (default 5) or more roles added in 7 days. n8n also skips a company already alerted in the last `alertCooldownDays` (default 28).
5. **Website contacts (optional, off by default)**: runs only when `enableContactEnrichment` is true (n8n: Workflow settings; Make: variable in module 1). Available from mid January 2027. With it off, rows go to the outputs with empty contact fields (`contact_status` = `contact enrichment off`). When on, one run of Website Contact Enrichment for the spike companies only. It reads the homepage, contact, about and team pages and returns public emails, phones and company profiles. n8n puts personal-looking addresses on the company domain first (`best_contact_email`) and role addresses such as info@ or sales@ in `role_emails`. It only reports what the company publishes on its own site; it does not look people up elsewhere.
6. **Outputs**: a row per company in the `Hiring spikes` tab and one Slack digest. Optional: POST each row as JSON to a webhook (Zapier, Make, Pipedream, your CRM) and, in n8n, create a HubSpot company per spike.

## Setup in 5 steps (n8n)

1. In n8n, create a workflow, open the menu and choose **Import from File**, then pick `hiring-spike-crm.n8n.json`. If the Apify node is missing on self-hosted n8n, install the community node `@apify/n8n-nodes-apify` (Settings > Community nodes).
2. Create credentials: **Apify API** (token from Apify Console > Settings > API & Integrations), **Google Sheets OAuth2** and **Slack**. For HubSpot, a private app token with `crm.objects.companies.write`.
3. Create a Google Sheet with a `Domains` tab (header `domain`, one company per row) and an empty `Hiring spikes` tab.
4. Open **Workflow settings** and set `spreadsheetUrl`, `slackChannel`, the spike rule and `maxSignalsCostUsd`. Keep `enableContactEnrichment` false (the contact step is available from mid January 2027). Leave `webhookUrl` empty and `sendToHubSpot` false unless you want them.
5. Click **Test workflow**, check the sheet and the Slack message, then **Activate**.

### Make

1. Create a scenario, **...** menu > **Import Blueprint**, pick `hiring-spike-crm.make-blueprint.json`.
2. Create the Apify, Google and Slack connections when Make asks.
3. Pick the spreadsheet for modules 2 and 7 and add two tabs: `Domains` (column A = domain) and `Hiring spikes` (header: date, company, domain, open_roles, new_7d, new_30d, momentum, top_teams, ats, careers_board_url). The contact route (modules 8 to 11) is off by default: its filter needs `enableContactEnrichment` = true in module 1. From mid January 2027 you can turn it on, pick the spreadsheet for module 11 and add a `Contacts` tab (header: date, domain, company, primary_email, all_emails, phones, linkedin, contact_page).
4. Pick the Slack channel (module 13). The last route (HTTP webhook) is optional: set its URL or delete the route.
5. Run once, then set a weekly schedule. Make has no public blueprint schema, so these files follow the structure of blueprints exported from Make; check each module after import.

## Cost per 100 companies (Minvaro prices, pay per event)

Default flow (contact step off): you pay only for Company Hiring Signals.

| Step | Price | 100 companies, worst case | 100 companies, typical |
|---|---|---|---|
| Company Hiring Signals | USD 0.01 per company whose board is found and read; no board found = free | USD 1.00 | about USD 0.80 (4 of 5 boards readable in our 2026-12-26 test run; 67% in a 189-company run on 2026-12-21, so USD 0.67) |
| **Total per weekly run** | | **USD 1.00** | **about USD 0.80** |

Weekly for a month, 100 companies: about USD 2.70 to 4. The run is capped by `maxSignalsCostUsd` (Apify stops charging at the cap). n8n, Make, Google Sheets and Slack costs are your own plans.

Optional contact step (from mid January 2027): Website Contact Enrichment costs USD 0.0012 per spike domain where a contact is found (nothing found = free), at most USD 0.12 per 100 companies, capped by `maxEnrichCostUsd`.

## Run it without the Apify node

Any HTTP client can call the same Actors synchronously and get the items back:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/minvaro~company-hiring-signals/run-sync-get-dataset-items?maxTotalChargeUsd=2" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"companies":["figma.com","linear.app"],"signalKeywords":["sales","engineer"],"includeJobTitles":false}'
```

Synchronous runs time out after 300 seconds; for long lists use the Apify node or start the run and read the dataset when it finishes.

## Good to know

- Tested end to end on 2026-12-26 in n8n 1.123 with `@apify/n8n-nodes-apify` 0.7.0 (contact step off, a manual trigger and stubs in place of the Google Sheets and Slack nodes): list cleanup, the Company Hiring Signals run, spike filter, row building, Slack digest text and the webhook and HubSpot switches all ran without errors.
- First run: every company that passes the rule is reported. In n8n later runs only report companies outside the cooldown.
- Companies with no supported job board (Workday, iCIMS, custom sites) come back as `no_supported_job_board_found` and are free.
- Some boards do not publish posting dates; those jobs count as open roles but not as new roles.
- Contact data (optional step, from mid January 2027) is what each company publishes on its own website. Follow the email and privacy rules of your country before contacting anyone.
- No credentials, IDs or pinned data are included in either file.

Related: [hiring surge account scoring](../../n8n/hiring-surge-account-scoring-slack.json) scores every account 0 to 100 instead of a yes/no spike rule.
