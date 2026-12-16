// Run Minvaro ATS Jobs Radar on Apify and print the results.
//
// Setup:
//   npm install apify-client
//   export APIFY_TOKEN=your_token
//   node example.js

const { ApifyClient } = require('apify-client');

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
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
};

(async () => {
    // Starts the Actor and waits for the run to finish.
    const run = await client.actor('minvaro/ats-jobs-radar').call(input);
    console.log(`Run ${run.id} finished with status ${run.status}`);

    const { items } = await client.dataset(run.defaultDatasetId).listItems();
    for (const item of items) {
        const row = {};
        for (const key of ["company", "title", "location", "remote", "postedAt", "url"]) row[key] = item[key];
        console.log(row);
    }
})().catch((err) => {
    console.error(err);
    process.exit(1);
});
