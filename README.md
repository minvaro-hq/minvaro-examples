# Minvaro examples

[![Listed in ToolIndex](https://toolindex.org/badges/toolindex.svg)](https://toolindex.org/)

Ready-to-run examples for [Minvaro](https://minvaro-hq.github.io/) web data tools on [Apify](https://apify.com/minvaro?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples): job postings, hiring signals, app reviews and domain availability. Every tool works from the Apify API, the official Python and Node.js clients, and the Apify MCP server for AI agents.

| Tool | What it does | Apify Store |
|---|---|---|
| ATS Jobs Radar | Every open job from company career sites on Greenhouse, Lever, Ashby, Workable, Recruitee and SmartRecruiters, with salary, remote and date filters and a new-jobs-only monitor mode. | [minvaro/ats-jobs-radar](https://apify.com/minvaro/ats-jobs-radar?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples) |
| Company Hiring Signals | Paste company websites and get hiring intent: open jobs, new jobs in 7 and 30 days, a momentum score, top functions, seniority, locations, remote share and salary range. | [minvaro/company-hiring-signals](https://apify.com/minvaro/company-hiring-signals?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples) |
| App Store Review Insights | Apple App Store reviews from many countries plus an insight report per app: rating by version and country, last 30 days, top complaint and praise terms. New-reviews-only monitor mode. | [minvaro/app-store-review-insights](https://apify.com/minvaro/app-store-review-insights?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples) |
| Brand Name & Domain Finder | Generate brandable names from keywords and check domain availability in bulk across .com, .io, .ai, .co and 1,000+ TLDs via official registry RDAP with DNS fallback. | [minvaro/brand-name-domain-finder](https://apify.com/minvaro/brand-name-domain-finder?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples) |

**Pricing:** pay per result, billed by Apify to your own account: USD 0.0015 per job (ATS Jobs Radar), USD 0.01 per company whose job board was read (Company Hiring Signals; no board, ambiguous match or unreachable board is free), USD 0.002 per domain checked, USD 0.0001 per review plus USD 0.02 per insight report (App Store and Google Play Review Insights). Set `maxTotalChargeUsd` on a run to cap spend. Apify's free plan includes USD 5 of usage a month. Current prices are on each Store page.

**Listed on:** [Official MCP Registry](https://registry.modelcontextprotocol.io/) · [mcpservers.org](https://mcpservers.org/servers/minvaro-hq/minvaro-examples) · [AllMCPs](https://allmcps.com/mcp/minvaro-web-data-tools)

[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/minvaro-hq/minvaro-examples)

## Get an Apify token

1. Create a free account at https://console.apify.com/sign-up.
2. Open **Settings > API & Integrations** (https://console.apify.com/settings/integrations) and copy your personal API token.
3. Export it: `export APIFY_TOKEN=your_token`. Never commit the token to git.

## Call a tool

### REST (curl)

Run an Actor synchronously and get its dataset items in one request:

```bash
curl -s -X POST \
  "https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies": ["stripe", "figma.com"], "keywords": ["engineer"], "maxResults": 20}'
```

Swap the Actor id (`minvaro~company-hiring-signals`, `minvaro~app-store-review-insights`, `minvaro~brand-name-domain-finder`) and the body (see each tool's `input.json`). For long runs use `POST /v2/acts/minvaro~ats-jobs-radar/runs` and read the dataset when it finishes.

### Python (apify-client)

```bash
pip install apify-client
```

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("minvaro/company-hiring-signals").call(
    run_input={"companies": ["figma.com", "notion.so"], "signalKeywords": ["security"]}
)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["company"], item.get("hiringMomentumScore"))
```

### Node.js (apify-client)

```bash
npm install apify-client
```

```js
const { ApifyClient } = require('apify-client');

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('minvaro/brand-name-domain-finder').call({
    keywords: ['data', 'mine'],
    tlds: ['com', 'io'],
    onlyAvailable: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((i) => i.domain));
```

### AI agents (Apify MCP server)

The hosted Apify MCP server exposes any Actor as a tool for MCP clients such as Claude Desktop, Cursor or VS Code. Pick the tools with the `tools` parameter:

```
https://mcp.apify.com?tools=minvaro/ats-jobs-radar,minvaro/company-hiring-signals
```

Example client configuration (`mcpServers` block):

```json
{
  "mcpServers": {
    "minvaro": {
      "url": "https://mcp.apify.com?tools=minvaro/ats-jobs-radar,minvaro/company-hiring-signals,minvaro/app-store-review-insights,minvaro/brand-name-domain-finder",
      "headers": { "Authorization": "Bearer YOUR_APIFY_TOKEN" }
    }
  }
}
```

**Use from AI agents (MCP):** this toolkit is listed in the official [MCP Registry](https://registry.modelcontextprotocol.io/) as `io.github.minvaro-hq/minvaro-web-data`, a remote server on the hosted Apify MCP server with all Minvaro tools. Its definition is in [`server.json`](server.json).

Clients that support OAuth can connect to `https://mcp.apify.com` and sign in with Apify instead of passing a header. Then ask your agent things like "Which of these 20 companies posted the most security roles this month?" and it calls the tool for you. See https://docs.apify.com/platform/integrations/mcp for client-specific setup.

**One click in VS Code / GitHub Copilot:** [Install in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522minvaro%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fmcp.apify.com%252F%253Ftools%253Dminvaro%252Fats-jobs-radar%252Cminvaro%252Fcompany-hiring-signals%252Cminvaro%252Fbrand-name-domain-finder%252Cminvaro%252Fapp-store-review-insights%252Cminvaro%252Fgoogle-play-review-insights%252Cminvaro%252Fshopify-price-monitor%252Cminvaro%252Fwebsite-contact-enrichment%2522%257D) (OAuth with Apify, no token in the link). The same entry is in [`.mcp.json`](.mcp.json), which Copilot, Claude Code and other clients read from the repository root. Setup steps for agents (Cline and others): [`llms-install.md`](llms-install.md).

**No Apify account?** An agent can buy a prepaid, spend-capped Apify token at [agi.apify.com](https://agi.apify.com/AGENTS.md) with x402, MPP, a card or Skyfire (minimum USD 1) and use it as the Bearer token.

## Agent frameworks (OpenAI Agents SDK, LangChain, LlamaIndex, Google ADK, CrewAI, n8n)

Ready examples that load the Minvaro tools from the remote MCP server are in [agents/](agents/README.md), plus an n8n AI Agent with MCP Client Tool workflow: [n8n/ai-agent-minvaro-mcp-client.json](n8n/ai-agent-minvaro-mcp-client.json). A static demo page is on Hugging Face: https://huggingface.co/spaces/minvaro/minvaro-web-data-mcp

## Agent skills (Claude Code, Codex)

Ready-made Agent Skills (SKILL.md packages) for AI coding agents that support them, such as Claude Code, Claude apps and Codex, are in [skills/](skills/). Each skill tells the agent when to use a Minvaro tool, how to call it through the Apify API with your own `APIFY_TOKEN`, and which output fields matter, with a standard-library Python script in `scripts/run_actor.py`.

| Skill | Tool |
|---|---|
| [website-contact-enrichment](skills/website-contact-enrichment/SKILL.md) | https://apify.com/minvaro/website-contact-enrichment (Store page not public yet) |
| [shopify-price-monitor](skills/shopify-price-monitor/SKILL.md) | https://apify.com/minvaro/shopify-price-monitor (Store page not public yet) |
| [ats-jobs-radar](skills/ats-jobs-radar/SKILL.md) | https://apify.com/minvaro/ats-jobs-radar |

Install for Claude Code: copy a skill folder into `~/.claude/skills/` (personal) or `.claude/skills/` (project).

## Claude Code plugin

This repository is also a Claude Code plugin marketplace ([`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json)). The plugin `minvaro-web-data` adds the 5 public Minvaro tools as MCP tools through the hosted Apify MCP server, plus the ATS jobs radar skill. Claude Code asks for your Apify API token once and keeps it in its credential store.

```
/plugin marketplace add minvaro-hq/minvaro-examples
/plugin install minvaro-web-data@minvaro
```

Or in one step on Claude Code 2.1.275 or later: `/plugin install minvaro-web-data --marketplace minvaro-hq/minvaro-examples`

## Run a ready example

Each tool has public example tasks with a saved input you can run in one click in your own Apify account:

| Tool | Example task |
|---|---|
| ATS Jobs Radar | [Greenhouse jobs at fintech companies](https://apify.com/minvaro/ats-jobs-radar/examples/greenhouse-jobs-fintech?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples) |
| Company Hiring Signals | [Hiring signals for a SaaS ABM list](https://apify.com/minvaro/company-hiring-signals/examples/hiring-signals-saas-abm-list?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples) |
| Brand Name & Domain Finder | [Bulk domain availability check](https://apify.com/minvaro/brand-name-domain-finder/examples/bulk-domain-availability-check?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples) |
| App Store Review Insights | [Headspace vs Calm reviews](https://apify.com/minvaro/app-store-review-insights/examples/headspace-vs-calm-reviews?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples) |
| Google Play Review Insights | [Duolingo Google Play reviews](https://apify.com/minvaro/google-play-review-insights/examples/duolingo-google-play-reviews?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples) |

## OpenAPI specs

OpenAPI 3.1 specs for Website Contact & Tech Stack Enrichment, Shopify Product & Price Monitor and ATS Jobs Radar, with copy-paste curl, Python and JavaScript calls, are in [openapi/](openapi/) and on the web at https://minvaro-hq.github.io/api/ . They call the Apify endpoint `run-sync-get-dataset-items` with `Authorization: Bearer $APIFY_TOKEN` and describe the output rows. Apify also serves a generated OpenAPI 3.0 file for every tool at `https://api.apify.com/v2/acts/minvaro~<tool>/builds/default/openapi.json`.

## Platform integrations (GitHub Actions, n8n node, Dify, Pipedream)

| Platform | What | Path |
|---|---|---|
| GitHub Actions | `uses: minvaro-hq/minvaro-examples/actions/run-minvaro@main`: run any Minvaro tool in a workflow, results as a JSON file, spend cap per run | [actions/run-minvaro](actions/run-minvaro) |
| n8n | Community node source `n8n-nodes-minvaro` (hiring signals, ATS jobs, domain checks); build and link on self-hosted n8n | [integrations/n8n-nodes-minvaro](integrations/n8n-nodes-minvaro) |
| Dify | Tool plugin source (3 tools, your Apify token, privacy policy included); package with the Dify plugin CLI | [integrations/dify-plugin](integrations/dify-plugin) |
| Pipedream | Two actions for your connected Apify account; `pd publish` to use them | [integrations/pipedream](integrations/pipedream) |

Every integration runs on your own Apify account and passes `maxTotalChargeUsd`, so no run costs more than you set.

## No-code automation templates

Ready-to-import workflows that run Minvaro tools on a schedule and send only what changed. No credentials are included; you connect your own Apify, Google Sheets and Slack accounts after import.

| Workflow | n8n | Activepieces | Make |
|---|---|---|---|
| Enrich company domains in Google Sheets with emails, socials and tech stack | [JSON](n8n/website-contact-enrichment-google-sheets.json) | [JSON](activepieces/website-contact-enrichment-google-sheets.json) | [Blueprint](make/website-contact-enrichment-google-sheets.blueprint.json) |
| Daily Shopify competitor price and stock alerts | [JSON](n8n/shopify-price-monitor-slack-alerts.json) | [JSON](activepieces/shopify-price-monitor-slack-alerts.json) | [Blueprint](make/shopify-price-monitor-slack-alerts.blueprint.json) |
| New jobs at target companies, daily | [JSON](n8n/ats-jobs-radar-slack-digest.json) | [JSON](activepieces/ats-jobs-radar-slack-digest.json) | [Blueprint](make/ats-jobs-radar-slack-digest.blueprint.json) |

Setup notes for each platform are in [n8n/](n8n/README.md), [activepieces/](activepieces/README.md) and [make/](make/README.md).

## Tools in detail

### [ATS Jobs Radar](https://apify.com/minvaro/ats-jobs-radar?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples)

Every open job from company career sites on Greenhouse, Lever, Ashby, Workable, Recruitee and SmartRecruiters, with salary, remote and date filters and a new-jobs-only monitor mode.

Input: `companies` (required): careers URLs, company websites, slugs or `ats:slug`. Optional filters: `keywords`, `excludeKeywords`, `locations`, `remoteOnly`, `postedWithinDays`, `minSalary`, `includeDescription`, `searchInDescription`, `onlyNewJobs` + `monitorId`, `maxJobsPerCompany`, `maxResults`.

Example input:

```json
{
  "companies": [
    "stripe",
    "figma.com",
    "jobs.ashbyhq.com/ramp"
  ],
  "keywords": [
    "engineer"
  ],
  "remoteOnly": false,
  "postedWithinDays": 30,
  "includeDescription": false,
  "maxResults": 50
}
```

Sample output item:

```json
{
  "ats": "ashby",
  "company": "ramp",
  "jobId": "34413f8d-26bf-4bbc-8ade-eb309a0e2245",
  "title": "Software Engineer, Security, Cloud",
  "department": "Engineering",
  "team": "Backend",
  "employmentType": "FullTime",
  "location": "New York, NY (HQ); Remote (Canada); Remote (US)",
  "remote": true,
  "workplaceType": "Hybrid",
  "salary": { "min": 211400, "max": 290600, "currency": "USD", "text": "$211.4K - $290.6K, Offers Equity" },
  "postedAt": "2026-04-07T17:12:00Z",
  "url": "https://jobs.ashbyhq.com/ramp/34413f8d-...",
  "applyUrl": "https://jobs.ashbyhq.com/ramp/34413f8d-.../application",
  "description": "Plain-text description..."
}
```

Code: [`ats-jobs-radar/`](ats-jobs-radar/)

### [Company Hiring Signals](https://apify.com/minvaro/company-hiring-signals?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples)

Paste company websites and get hiring intent: open jobs, new jobs in 7 and 30 days, a momentum score, top functions, seniority, locations, remote share and salary range.

Input: `companies` (required): websites, careers URLs or names. Optional: `signalKeywords` (count open roles whose title contains each word), `includeJobTitles` (up to 50 newest titles instead of 5).

Example input:

```json
{
  "companies": [
    "figma.com",
    "notion.so",
    "linear.app"
  ],
  "signalKeywords": [
    "security",
    "data"
  ],
  "includeJobTitles": false
}
```

Sample output item:

```json
{
  "input": "figma.com",
  "company": "Figma",
  "ats": "greenhouse",
  "careersBoardUrl": "https://boards.greenhouse.io/figma",
  "isHiring": true,
  "openJobs": 153,
  "newJobsLast7Days": 12,
  "newJobsLast30Days": 41,
  "hiringMomentumScore": 92,
  "remoteShare": 0.18,
  "topFunctions": [{ "name": "Engineering", "count": 48 }, { "name": "Sales", "count": 31 }],
  "topLocations": [{ "name": "San Francisco, CA", "count": 50 }],
  "salaryRange": { "currency": "USD", "min": 120000, "max": 350000 },
  "signalKeywordMatches": [{ "keyword": "security", "openJobs": 6 }]
}
```

Code: [`company-hiring-signals/`](company-hiring-signals/)

### [App Store Review Insights](https://apify.com/minvaro/app-store-review-insights?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples)

Apple App Store reviews from many countries plus an insight report per app: rating by version and country, last 30 days, top complaint and praise terms. New-reviews-only monitor mode.

Input: `apps` (required): App Store URLs, numeric ids or app names. Optional: `countries` (two-letter codes or `top`), `maxReviewsPerCountry` (50 to 500), `minRating`, `maxRating`, `keywords`, `outputReviews`, `insightReport`, `onlyNewReviews`. Review items (`type: review`) carry appId, appName, country, rating, title, text, appVersion, date, userName, reviewId.

Example input:

```json
{
  "apps": [
    "https://apps.apple.com/us/app/notion-notes-tasks-ai/id1232780281"
  ],
  "countries": [
    "us",
    "gb"
  ],
  "maxReviewsPerCountry": 100,
  "outputReviews": false,
  "insightReport": true
}
```

Sample output item:

```json
{
  "type": "insight-report",
  "appName": "Notion: Notes, Tasks, AI",
  "reviewsAnalyzed": 1840,
  "countriesAnalyzed": 4,
  "averageRecentRating": 4.1,
  "ratingDistribution": { "1": 210, "2": 90, "3": 140, "4": 300, "5": 1100 },
  "negativeShare": 0.16,
  "last30Days": { "reviews": 120, "avgRating": 3.8 },
  "ratingByVersion": [{ "version": "6.9", "reviews": 230, "avgRating": 3.6 }],
  "ratingByCountry": [{ "country": "us", "reviews": 500, "avgRating": 4.0 }],
  "topComplaintTerms": [{ "term": "offline", "mentions": 41 }, { "term": "slow", "mentions": 33 }],
  "topPraiseTerms": [{ "term": "organized", "mentions": 52 }],
  "sampleComplaints": [{ "rating": 1, "title": "...", "text": "..." }]
}
```

Code: [`app-store-review-insights/`](app-store-review-insights/)

### [Brand Name & Domain Finder](https://apify.com/minvaro/brand-name-domain-finder?utm_source=github&utm_medium=readme&utm_campaign=minvaro-examples)

Generate brandable names from keywords and check domain availability in bulk across .com, .io, .ai, .co and 1,000+ TLDs via official registry RDAP with DNS fallback.

Input: All fields optional; give `keywords`, `names` or `domains`. Others: `nameStyle` (`mixed`, `invented`, `descriptive`), `maxGeneratedNames`, `tlds`, `onlyAvailable`, `maxDomains`. A `SHORTLIST` record with the best names is saved in the run's key-value store.

Example input:

```json
{
  "keywords": [
    "data",
    "mine",
    "value"
  ],
  "nameStyle": "invented",
  "maxGeneratedNames": 20,
  "tlds": [
    "com",
    "io",
    "ai"
  ],
  "onlyAvailable": true
}
```

Sample output item:

```json
{
  "domain": "datora.com",
  "name": "datora",
  "tld": "com",
  "status": "available",
  "method": "rdap",
  "nameScore": 100,
  "registrar": null,
  "createdAt": null,
  "expiresAt": null,
  "source": "generated",
  "note": "Not registered at the registry. Premium or reserved names may still apply."
}
```

Code: [`brand-name-domain-finder/`](brand-name-domain-finder/)

## Use cases

See [docs/use-cases.md](docs/use-cases.md): recruiting job feeds, sales prospecting by hiring momentum, ASO competitor monitoring and brand naming.

## Repository layout

```
<tool>/README.md          what the tool does, input and sample output
<tool>/input.json         example input
<tool>/python/example.py  run with apify-client for Python
<tool>/node/example.js    run with apify-client for Node.js
docs/use-cases.md         practical workflows
openapi/                  OpenAPI 3.1 specs plus curl, Python and JavaScript examples
skills/                   Agent Skills (SKILL.md) for Claude Code, Codex and other agents
```

## Support

Questions or feature requests: open an issue in this repo or use the Issues tab on the tool's Apify Store page.

## License

[MIT](LICENSE)
