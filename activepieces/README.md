# Activepieces flows for Minvaro tools

Template JSON in the shape returned by the public Activepieces templates API (`flows[].trigger` with nested steps), using the official [Apify piece](https://github.com/activepieces/activepieces/tree/main/packages/pieces/community/apify) (`@activepieces/piece-apify`, action **Run Actor** with **Wait for finish** on).

| File | Trigger | Steps after the trigger |
|---|---|---|
| `website-contact-enrichment-google-sheets.json` | Google Sheets: new row (domain in column A) | Run Actor, Code (flatten result), Google Sheets: update row (columns B to J) |
| `website-contact-enrichment-google-sheets-batch.json` | Schedule: every day 8:00 UTC | Google Sheets: find rows (status column B empty), Code (build `rows` with the row number as id, up to 200), Run Actor once for the whole batch, Code (match results to rows by `inputIds`, the rest `no_result`), Loop: Google Sheets update row (columns B to J) |
| `shopify-price-monitor-slack-alerts.json` | Schedule: every day 8:00 UTC | Run Actor (monitor mode), Code (changes and digest), Router, Google Sheets: insert rows, Slack: send message |
| `ats-jobs-radar-slack-digest.json` | Schedule: every day 8:00 UTC | Run Actor (`onlyNewJobs`), Code (group by company), Router, Google Sheets: insert rows, Slack: send message |

## Import

1. In Activepieces, create a flow and use **Import flow**, choosing the JSON file.
2. Connect Apify (API key), Google Sheets and Slack on each step; pick the spreadsheet, sheet and channel (left empty on purpose).
3. Check the Actor input JSON in the Run Actor step, test each step, then publish.

Sheet headers expected by the insert steps: Shopify `detected_at, store, change, product, variant, price, previous_price, change_percent, url`; ATS `found_at, company, title, location, remote, posted_at, ats, url`. Contact enrichment writes to columns B to J of the triggering row: status, company, primary email, all emails, phones, LinkedIn, tech stack, contact page, enriched at. When the Actor returns no item (no public contact or the site failed; since 2026-12-18 only domains with a contact return rows) the row gets status `no_result` and the reason pointer in the contact page column; the run's `RUN_SUMMARY` record has the exact reason.

No connections or credentials are included.
