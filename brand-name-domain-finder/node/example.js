// Run Minvaro Brand Name & Domain Finder on Apify and print the results.
//
// Setup:
//   npm install apify-client
//   export APIFY_TOKEN=your_token
//   node example.js

const { ApifyClient } = require('apify-client');

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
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
};

(async () => {
    // Starts the Actor and waits for the run to finish.
    const run = await client.actor('minvaro/brand-name-domain-finder').call(input);
    console.log(`Run ${run.id} finished with status ${run.status}`);

    const { items } = await client.dataset(run.defaultDatasetId).listItems();
    for (const item of items) {
        const row = {};
        for (const key of ["domain", "status", "method", "nameScore"]) row[key] = item[key];
        console.log(row);
    }
})().catch((err) => {
    console.error(err);
    process.exit(1);
});
