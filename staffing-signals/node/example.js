// Staffing BD signals with Minvaro on Apify: accounts with N+ engineering roles, then their roles open M+ days.
//
// Setup (Node 18+, no packages):
//   export APIFY_TOKEN=your_token
//   node example.js
// Optional env: COMPANIES, MIN_ENG (20), MIN_DAYS (60), MAX_USD (budget cap per run, 0.50).

const TOKEN = process.env.APIFY_TOKEN;
const COMPANIES = (process.env.COMPANIES || 'databricks,gitlab.com,supabase,clickhouse,sentry,vanta,linear.app').split(',').map((s) => s.trim()).filter(Boolean);
const MIN_ENG = Number(process.env.MIN_ENG || 20);
const MIN_DAYS = Number(process.env.MIN_DAYS || 60);
const MAX_USD = process.env.MAX_USD || '0.50';

// Run an Actor synchronously and return its dataset items; maxTotalChargeUsd caps the cost of the run.
async function run(actor, input) {
    const url = `https://api.apify.com/v2/acts/${actor}/run-sync-get-dataset-items?maxTotalChargeUsd=${MAX_USD}&clean=1`;
    const res = await fetch(url, { method: 'POST', headers: { Authorization: `Bearer ${TOKEN}`, 'Content-Type': 'application/json' }, body: JSON.stringify(input) });
    if (!res.ok) throw new Error(`${actor}: HTTP ${res.status} ${await res.text()}`);
    return res.json();
}

(async () => {
    const accounts = await run('minvaro~company-hiring-signals', { companies: COMPANIES, signalKeywords: ['engineer', 'developer'], maxItems: COMPANIES.length });
    const keep = accounts
        .map((a) => ({ ...a, engineerRoles: (a.signalKeywordMatches || []).find((m) => m.keyword === 'engineer')?.openJobs || 0 }))
        .filter((a) => a.status === 'ok' && a.engineerRoles >= MIN_ENG);
    console.log(`${keep.length} of ${accounts.length} companies have ${MIN_ENG}+ open engineering roles`);
    for (const a of keep) console.log(`  ${a.company}: ${a.engineerRoles} engineering roles, ${a.newJobsLast30Days} new in 30 days, ${a.careersBoardUrl}`);
    if (!keep.length) return;

    const jobs = await run('minvaro~ats-jobs-radar', { companies: keep.map((a) => a.careersBoardUrl), includeDescription: false, maxResults: 300 });
    const roles = jobs
        .filter((j) => j.jobId && j.postedAt)
        .map((j) => ({ company: j.company, title: j.title, daysOpen: Math.floor((Date.now() - Date.parse(j.postedAt)) / 86400000), url: j.url }))
        .filter((r) => r.daysOpen >= MIN_DAYS)
        .sort((a, b) => b.daysOpen - a.daysOpen);
    console.log(`${roles.length} roles open ${MIN_DAYS}+ days`);
    for (const r of roles.slice(0, 20)) console.log(`  ${r.daysOpen} days  ${r.company}  ${r.title}  ${r.url}`);
})().catch((err) => { console.error(err); process.exit(1); });
