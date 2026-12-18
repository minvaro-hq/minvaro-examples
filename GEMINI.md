# Minvaro web data tools

These MCP tools run Minvaro Actors on Apify with the user's own Apify token. Each run is billed to the user's Apify account at the pay-per-event price shown on the Actor's Store page.

- ats-jobs-radar: open jobs from public ATS boards (Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee, Rippling). Set maxResults to keep runs small.
- company-hiring-signals: one row per company with open roles, departments and hiring momentum, for account lists.
- brand-name-domain-finder: checks name ideas or a list of names for available domains.
- app-store-review-insights and google-play-review-insights: recent reviews plus an optional summary report per app.

Good practice: start with a small maxResults, confirm the output fields, then scale. Examples and ready tasks: https://minvaro-hq.github.io/mcp/
