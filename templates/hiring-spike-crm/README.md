# Hiring spike to CRM alert (n8n and Make)

Every week this workflow checks the public job boards of the companies on your list, keeps the ones that are hiring hard, finds the public contacts on their websites, and sends the result to Google Sheets, Slack and (optionally) your CRM or any webhook.

Use it to reach companies with budget before your competitors do: a company that adds 5 roles in a week or keeps 15+ roles open is spending, and usually needs help (recruiters, agencies, tools, contractors).

| File | What it is |
|---|---|
| `hiring-spike-crm.n8n.json` | n8n workflow (official Apify node `@apify/n8n-nodes-apify`, operation *Run actor and get dataset*), 18 nodes plus sticky notes |
| `hiring-spike-crm.make-blueprint.json` | Make scenario blueprint with the same flow (official Apify app, Google Sheets, Slack, optional HTTP webhook) |

## How it works

1. **Schedule**: Monday 8:00 (n8n). In Make, set the schedule after import.
2. **Your list**: reads the `domain` column of a `Domains` tab in Google Sheets (acme.com or https://acme.com; duplicates and blanks skipped).
3. **Hiring signals**: one run of [Company Hiring Signals](https://apify.com/minvaro/company-hiring-signals) for the whole list. It finds each company's public board (Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee, Rippling) and returns open roles, roles added in 7 and 30 days, momentum score, top teams and keyword matches.
4. **Spike rule**: keeps companies with `minOpenRoles` (default 15) or more open roles, or `minNewRoles7d` (default 5) or more roles added in 7 days. n8n also skips a company already alerted in the last `alertCooldownDays` (default 28).
5. **Website contacts**: one run of [Website Contact Enrichment](https://apify.com/minvaro/website-contact-enrichment) for the spike companies only. It reads the homepage, contact, about and team pages and returns public emails, phones and company profiles. n8n puts personal-looking addresses on the company domain first (`best_contact_email`) and role addresses such as info@ or sales@ in `role_emails`. It only reports what the company publishes on its own site; it does not look people up elsewhere.
6. **Outputs**: a row per company in the `Hiring spikes` tab and one Slack digest. Optional: POST each row as JSON to a webhook (Zapier, Make, Pipedream, your CRM) and, in n8n, create a HubSpot company per spike.

## Setup in 5 steps (n8n)

1. In n8n, create a workflow, open the menu and choose **Import from File**, then pick `hiring-spike-crm.n8n.json`. If the Apify node is missing on self-hosted n8n, install the community node `@apify/n8n-nodes-apify` (Settings > Community nodes).
2. Create credentials: **Apify API** (token from Apify Console > Settings > API & Integrations), **Google Sheets OAuth2** and **Slack**. For HubSpot, a private app token with `crm.objects.companies.write`.
3. Create a Google Sheet with a `Domains` tab (header `domain`, one company per row) and an empty `Hiring spikes` tab.
4. Open **Workflow settings** and set `spreadsheetUrl`, `slackChannel`, the spike rule and the two cost caps. Leave `webhookUrl` empty and `sendToHubSpot` false unless you want them.
5. Click **Test workflow**, check the sheet and the Slack message, then **Activate**.

### Make

1. Create a scenario, **...** menu > **Import Blueprint**, pick `hiring-spike-crm.make-blueprint.json`.
2. Create the Apify, Google and Slack connections when Make asks.
3. Pick the spreadsheet for modules 2, 7 and 11 and add three tabs: `Domains` (column A = domain), `Hiring spikes` (header: date, company, domain, open_roles, new_7d, new_30d, momentum, top_teams, ats, careers_board_url) and `Contacts` (header: date, domain, company, primary_email, all_emails, phones, linkedin, contact_page). Join the two tabs on `domain` (for example with XLOOKUP).
4. Pick the Slack channel (module 13). The last route (HTTP webhook) is optional: set its URL or delete the route.
5. Run once, then set a weekly schedule. Make has no public blueprint schema, so these files follow the structure of blueprints exported from Make; check each module after import.

## Cost per 100 companies (Minvaro prices, pay per event)

| Step | Price | 100 companies, worst case | 100 companies, typical |
|---|---|---|---|
| Company Hiring Signals | USD 0.01 per company whose board is found and read; no board found = free | USD 1.00 | USD 0.67 (67% of companies had a readable board in our 2026-12-21 run of 189 companies) |
| Website Contact Enrichment | USD 0.0012 per domain where a contact is found; nothing found = free | USD 0.12 | USD 0.07 (87% of read boards passed the default rule in that run; charged only when a contact is found) |
| **Total per weekly run** | | **USD 1.12** | **about USD 0.74** |

Weekly for a month, 100 companies: about USD 3 to 4.50. Both runs are capped by `maxSignalsCostUsd` and `maxEnrichCostUsd` (Apify stops charging at the cap). n8n, Make, Google Sheets and Slack costs are your own plans.

## Run it without the Apify node

Any HTTP client can call the same Actors synchronously and get the items back:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/minvaro~company-hiring-signals/run-sync-get-dataset-items?maxTotalChargeUsd=2" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"companies":["figma.com","linear.app"],"signalKeywords":["sales","engineer"],"includeJobTitles":false}'
```

Swap `company-hiring-signals` for `website-contact-enrichment` and send `{"domains":[...],"scanAllKeyPages":true}` for the contact step. Synchronous runs time out after 300 seconds; for long lists use the Apify node or start the run and read the dataset when it finishes.

## Good to know

- First run: every company that passes the rule is reported. In n8n later runs only report companies outside the cooldown.
- Companies with no supported job board (Workday, iCIMS, custom sites) come back as `no_supported_job_board_found` and are free.
- Some boards do not publish posting dates; those jobs count as open roles but not as new roles.
- Contact data is what each company publishes on its own website. Follow the email and privacy rules of your country before contacting anyone.
- No credentials, IDs or pinned data are included in either file.

Related: [hiring surge account scoring](../../n8n/hiring-surge-account-scoring-slack.json) scores every account 0 to 100 instead of a yes/no spike rule.
