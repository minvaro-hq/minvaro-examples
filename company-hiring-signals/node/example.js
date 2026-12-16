// Run Minvaro Company Hiring Signals on Apify and print the results.
//
// Setup:
//   npm install apify-client
//   export APIFY_TOKEN=your_token
//   node example.js

const { ApifyClient } = require('apify-client');

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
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
};

(async () => {
    // Starts the Actor and waits for the run to finish.
    const run = await client.actor('minvaro/company-hiring-signals').call(input);
    console.log(`Run ${run.id} finished with status ${run.status}`);

    const { items } = await client.dataset(run.defaultDatasetId).listItems();
    for (const item of items) {
        const row = {};
        for (const key of ["company", "ats", "openJobs", "newJobsLast30Days", "hiringMomentumScore"]) row[key] = item[key];
        console.log(row);
    }
})().catch((err) => {
    console.error(err);
    process.exit(1);
});
