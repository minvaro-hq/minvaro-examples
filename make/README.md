# Make blueprints for Minvaro tools

Scenario blueprints for the official [Apify app on Make](https://docs.apify.com/platform/integrations/make). Modules used: `apify:runActorNew` (Run an Actor, synchronous), `apify:fetchDatasetItems` (Get Dataset Items), `google-sheets:filterRows`, `google-sheets:updateRow`, `google-sheets:addRow`, `builtin:BasicRouter`, `builtin:BasicAggregator`, `util:SetVariables`, `util:TextAggregator`, `builtin:Ignore` (error handler) and `slack:CreateMessage`.

| File | Flow |
|---|---|
| `website-contact-enrichment-google-sheets.blueprint.json` | Search rows where column A (domain) is filled and column B (status) is empty, up to 25. For each row mark it `no_result` (column B) with today's date (column J), run the Actor at 256 MB, and when it returns an item (a contact was found) update columns B to J with it. The Actor returns no item for domains without contact or with errors since 2026-12-18; the run's `RUN_SUMMARY` record says why. |
| `website-contact-enrichment-google-sheets-batch.blueprint.json` | Batch mode (Actor build 1.1.9+): search up to 200 rows where column A (domain) is filled and column B (status) is empty, mark each `no_result` with today's date, aggregate them into one `rows` list (`{domain, id: row number}`), run the Actor **once** for the whole batch with a USD 0.30 cap, get the items and update each row by `inputId` (columns B to J). One run instead of one per row: faster, and one start cost instead of 200. |
| `shopify-price-monitor-slack-alerts.blueprint.json` | Run the monitor, get items, then a router: changed rows go to Google Sheets; price drops and restocks also go to Slack. |
| `ats-jobs-radar-slack-digest.blueprint.json` | Run the radar with `onlyNewJobs`, get items, then a router: each new job goes to Google Sheets and to Slack. |
| `hiring-surge-account-scoring-slack.blueprint.json` | Weekly hiring surge scoring (same idea as the n8n template): a **Settings** module, one Company Hiring Signals run for the whole list with a cost cap, then for each company a 0 to 100 score (fresh volume 30, surge against its own baseline 30, target teams and keywords 25, seniority 15) built with Make functions, an upsert into a **Scores** tab (header in `scores-header-make.csv` on the [template page](https://minvaro-hq.github.io/templates/hiring-surge-scoring/), columns A to Z; the last five keep baseline and alert state), and one Slack digest for new hot accounts. A failed run or a start error posts the reason to Slack. Volume points come in steps (1, 2, 5, 10, 20, 40 new roles) and the baseline after two runs is a running average (70% previous, 30% latest), because Make has no code step on the free plan. |
| `../templates/hiring-spike-crm/hiring-spike-crm.make-blueprint.json` | Hiring spike to CRM alert: domains from a `Domains` tab, one Company Hiring Signals run, spike filter (15+ open roles or 5+ new in 7 days), spike rows to `Hiring spikes`, one batch Website Contact Enrichment run to `Contacts`, Slack digest, optional webhook route. See [its README](../templates/hiring-spike-crm/README.md). |

Public preview of the hiring surge scenario on Make: https://us2.make.com/public/shared-scenario/R0OcnamHzxE/hiring-surge-account-scoring-minvaro-te

## Import

1. In Make, create a scenario, open the **...** menu and choose **Import Blueprint**.
2. Create the Apify, Google and Slack connections when Make asks, then pick the spreadsheet, sheet and channel (left empty on purpose).
3. Run once, then set the schedule (for example daily) in the scenario settings.

The ATS radar returns every current opening on its first run; turn off the Slack route for that first run if you do not want one message per job. Make has no public schema for blueprints, so these files follow the structure of blueprints exported from Make; check each module after import.
