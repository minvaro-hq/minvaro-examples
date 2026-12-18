# Make blueprints for Minvaro tools

Scenario blueprints for the official [Apify app on Make](https://docs.apify.com/platform/integrations/make). Modules used: `apify:runActorNew` (Run an Actor, synchronous), `apify:fetchDatasetItems` (Get Dataset Items), `google-sheets:filterRows`, `google-sheets:updateRow`, `google-sheets:addRow`, `builtin:BasicRouter` and `slack:CreateMessage`.

| File | Flow |
|---|---|
| `website-contact-enrichment-google-sheets.blueprint.json` | Search rows where column A (domain) is filled and column B (status) is empty, up to 25. For each row mark it `no_result` (column B) with today's date (column J), run the Actor at 256 MB, and when it returns an item (a contact was found) update columns B to J with it. The Actor returns no item for domains without contact or with errors since 2026-12-18; the run's `RUN_SUMMARY` record says why. |
| `shopify-price-monitor-slack-alerts.blueprint.json` | Run the monitor, get items, then a router: changed rows go to Google Sheets; price drops and restocks also go to Slack. |
| `ats-jobs-radar-slack-digest.blueprint.json` | Run the radar with `onlyNewJobs`, get items, then a router: each new job goes to Google Sheets and to Slack. |

## Import

1. In Make, create a scenario, open the **...** menu and choose **Import Blueprint**.
2. Create the Apify, Google and Slack connections when Make asks, then pick the spreadsheet, sheet and channel (left empty on purpose).
3. Run once, then set the schedule (for example daily) in the scenario settings.

The ATS radar returns every current opening on its first run; turn off the Slack route for that first run if you do not want one message per job. Make has no public schema for blueprints, so these files follow the structure of blueprints exported from Make; check each module after import.
