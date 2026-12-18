// Job feed with Minvaro ATS Jobs Radar on Apify: only new jobs since the last run, one normalized JSON per line.
//
// Setup (Node 18+, no packages):
//   export APIFY_TOKEN=your_token
//   node example.js
// Optional env: COMPANIES, MONITOR_ID (job-feed-main), MAX_USD (budget cap per run, 1), INGEST_URL, INGEST_TOKEN.

const fs = require('fs');

const TOKEN = process.env.APIFY_TOKEN;
const COMPANIES = (process.env.COMPANIES || 'greenhouse:stripe,greenhouse:figma,lever:palantir,ashby:ramp,apply.workable.com/huggingface,careers.smartrecruiters.com/Wise')
    .split(',').map((s) => s.trim()).filter(Boolean);
const MONITOR_ID = process.env.MONITOR_ID || 'job-feed-main';
const MAX_USD = process.env.MAX_USD || '1';

async function post(url, body, headers = {}) {
    const res = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json', ...headers }, body: JSON.stringify(body) });
    if (!res.ok) throw new Error(`${url}: HTTP ${res.status} ${await res.text()}`);
    const text = await res.text();
    return text ? JSON.parse(text) : null;
}

(async () => {
    // maxTotalChargeUsd stops the run cleanly at the cap; a run with no new jobs charges nothing.
    const items = await post(`https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items?maxTotalChargeUsd=${MAX_USD}&clean=1`,
        { companies: COMPANIES, onlyNewJobs: true, monitorId: MONITOR_ID, includeDescription: false, maxJobsPerCompany: 2000, maxResults: 600 },
        { Authorization: `Bearer ${TOKEN}` });
    const jobs = items.filter((j) => j.jobId).map((j) => ({
        id: `${j.ats}:${j.companySlug || j.company}:${j.jobId}`, ats: j.ats, company: j.company, title: j.title,
        department: j.department || j.team || null, location: j.location || null, remote: j.remote === true,
        salary_min: j.salary?.min ?? null, salary_max: j.salary?.max ?? null, salary_currency: j.salary?.currency ?? null,
        posted_at: j.postedAt || null, url: j.url, apply_url: j.applyUrl || j.url,
    }));
    fs.writeFileSync('jobs.jsonl', jobs.map((j) => JSON.stringify(j)).join('\n') + (jobs.length ? '\n' : ''));
    console.log(`${jobs.length} new jobs written to jobs.jsonl (monitorId ${MONITOR_ID})`);
    if (process.env.INGEST_URL) {
        const auth = process.env.INGEST_TOKEN ? { Authorization: `Bearer ${process.env.INGEST_TOKEN}` } : {};
        for (const job of jobs) await post(process.env.INGEST_URL, job, auth); // upsert on your side by id
        console.log(`posted ${jobs.length} jobs to ${process.env.INGEST_URL}`);
    }
})().catch((err) => { console.error(err); process.exit(1); });
