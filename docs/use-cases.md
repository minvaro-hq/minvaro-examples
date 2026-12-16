# Use cases

Practical workflows built on Minvaro tools. Each one runs on a schedule in Apify (Console > Schedules) and can push results to a webhook, Google Sheets, Slack or your own database through Apify integrations.

## 1. Recruiting and job board feeds (ATS Jobs Radar)

- **Niche job board:** list the companies you cover in `companies`, filter with `keywords`, `locations` and `remoteOnly`, and turn on `onlyNewJobs` with a fixed `monitorId`. A daily schedule then returns only openings that are new since the last run.
- **Candidate alerts:** set `minSalary` and `postedWithinDays: 7` to send candidates fresh, paid roles that match their profile.
- **Market research:** pull every open job for a peer group and compare departments, locations and salary bands.

## 2. Sales prospecting by hiring momentum (Company Hiring Signals)

- **Account scoring:** paste your target account domains into `companies`. Sort by `hiringMomentumScore` and `newJobsLast30Days` to find accounts that are growing now.
- **Intent by function:** put the team you sell into in `signalKeywords` (for example `security`, `data engineer`, `RevOps`). Accounts opening those roles are often building or buying in that area.
- **CRM enrichment:** run weekly and write `openJobs`, `remoteShare` and `topFunctions` to your CRM. Combine with ATS Jobs Radar when you need the individual postings.

## 3. ASO and competitor monitoring (App Store Review Insights)

- **Competitor teardown:** add your app and competitors to `apps`, set `countries: ["top"]` and keep `insightReport` on. Compare `topComplaintTerms` and `ratingByVersion` to see which releases hurt ratings.
- **Release watch:** schedule daily with `onlyNewReviews: true` and `maxRating: 2` to catch new low-star reviews after a launch.
- **Topic tracking:** use `keywords` such as `crash`, `subscription` or `login` to keep only reviews about a specific problem.

## 4. Naming and domains (Brand Name & Domain Finder)

- **Startup naming:** give 3 to 5 `keywords`, choose `nameStyle: "invented"` and `onlyAvailable: true`. Read the `SHORTLIST` record for the best names with a free .com first.
- **Bulk checks:** paste your own ideas in `names` or exact `domains` to verify many options at once with registry RDAP data.
- **Portfolio review:** check `createdAt` and `expiresAt` of registered domains you are watching.

## AI agents

All four tools are available to AI agents through the Apify MCP server (`https://mcp.apify.com?actors=minvaro/<tool>`). An agent can, for example, take a list of target accounts, call Company Hiring Signals, and draft a short summary of which accounts are hiring in your buyer's function.
