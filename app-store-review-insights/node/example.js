// Run Minvaro App Store Review Insights on Apify and print the results.
//
// Setup:
//   npm install apify-client
//   export APIFY_TOKEN=your_token
//   node example.js

const { ApifyClient } = require('apify-client');

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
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
};

(async () => {
    // Starts the Actor and waits for the run to finish.
    const run = await client.actor('minvaro/app-store-review-insights').call(input);
    console.log(`Run ${run.id} finished with status ${run.status}`);

    const { items } = await client.dataset(run.defaultDatasetId).listItems();
    for (const item of items) {
        const row = {};
        for (const key of ["type", "appName", "reviewsAnalyzed", "averageRecentRating", "topComplaintTerms"]) row[key] = item[key];
        console.log(row);
    }
})().catch((err) => {
    console.error(err);
    process.exit(1);
});
