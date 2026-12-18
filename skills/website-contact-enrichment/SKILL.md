---
name: website-contact-enrichment
description: Enrich a list of company websites or domains with public emails (each with the page it was found on), phone numbers, social profiles and tech stack, using the Minvaro Website Contact & Tech Stack Enrichment Actor on Apify. Use when the user asks to find contact emails for companies, enrich a lead list of domains, build a prospect sheet, or detect which CMS, ecommerce platform or analytics a site uses.
---

# Website contact and tech stack enrichment

Runs `minvaro/website-contact-enrichment` on Apify and returns one record per domain where a contact was found (the billable ones). Every other domain is listed with its reason in the run's `RUN_SUMMARY` record.
Store page: https://apify.com/minvaro/website-contact-enrichment

## Requirements

- An Apify API token in `APIFY_TOKEN` (the user's own account; runs are billed there under the pricing on the Store page).
- Python 3 (standard library only) or curl.

## Steps

1. Collect the domains (bare domains or URLs). Deduplicate them.
2. Run:

```bash
python3 scripts/run_actor.py '{"domains": ["apify.com", "basecamp.com"], "maxPagesPerDomain": 5}' --max-charge 1.00
```

3. Each output line is one JSON record. Useful fields: `domain`, `companyName`, `primaryEmail`, `emails`, `emailSources` (page per email), `phones`, `linkedin`, `socialProfiles`, `techStack`, `techByCategory`, `contactPage`, `hasContactData`, `status`, `sourceUrl`.
4. Report the emails together with their source pages so the user can verify them. Domains with no record had no public contact or failed: read `GET https://api.apify.com/v2/key-value-stores/{defaultKeyValueStoreId}/records/RUN_SUMMARY` (status `found`, `no_contact`, `error`, `not_processed`, plus `reason`) and tell the user which ones and why.

## Input options

- `domains` (array, required in practice): domains or URLs.
- `maxPagesPerDomain` (default 5): homepage plus contact, about, team, imprint pages.
- `includeGenericEmails` (default true): keep info@, sales@, support@.
- `onlySameDomainEmails` (default false): drop emails from other domains.
- `detectTechStack` (default true), `respectRobotsTxt` (default true), `maxItems` (domains per run, cost cap, 0 = no limit).
- `includeNoResultRows` (default false): also write a free row per domain without a result to the separate dataset `minvaro-contact-no-results` (never charged, never in the default dataset).

## Notes

- Reads public pages only, no login to the target site. Follow privacy and anti-spam law (GDPR, CAN-SPAM) when contacting anyone found.
- Large lists: use `POST /v2/acts/minvaro~website-contact-enrichment/runs` and read the dataset later; sync calls stop at 300 seconds.
- OpenAPI 3.1 spec: https://minvaro-hq.github.io/api/website-contact-enrichment.openapi.json
