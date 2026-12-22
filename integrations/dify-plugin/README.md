# Minvaro Web Data: Dify plugin (source)

Three tools for Dify agents and workflows, run on your own Apify account:

| Tool | Input | Output |
|---|---|---|
| Company hiring signals | company websites | open jobs, new jobs in 7 and 30 days, hiring momentum score, top functions and locations |
| Open jobs from company ATS boards | websites, ATS slugs or board URLs, title keywords | one item per open job (Greenhouse, Lever, Ashby, Workable, Recruitee, SmartRecruiters) |
| Domain availability | names, TLDs | availability per domain (registry RDAP with DNS fallback) |

Setup: install the plugin, then add your Apify API token (Settings > API & Integrations in Apify Console; a scoped token with Run on the minvaro Actors is enough). Every call passes `maxTotalChargeUsd` (default USD 0.50) so a run never costs more than you set. Prices per result: https://apify.com/minvaro

## Status

Source only. Package it with the Dify plugin CLI (`dify plugin package ./dify-plugin`) and install the `.difypkg` locally. Not yet submitted to the Dify Marketplace.

Privacy: see PRIVACY.md. License: MIT.
