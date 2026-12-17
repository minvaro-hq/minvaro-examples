// export APIFY_TOKEN=... first; node example.mjs
const res = await fetch("https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items?timeout=120", {
  method: "POST",
  headers: { Authorization: `Bearer ${process.env.APIFY_TOKEN}`, "Content-Type": "application/json" },
  body: JSON.stringify({"companies": ["stripe", "jobs.ashbyhq.com/ramp"], "keywords": ["engineer"], "maxJobsPerCompany": 20}),
});
if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
const rows = await res.json();
console.log(rows.length, rows[0]);
