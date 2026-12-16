# App Store Review Insights

Apple App Store reviews from many countries plus an insight report per app: rating by version and country, last 30 days, top complaint and praise terms. New-reviews-only monitor mode.

Apify Store: https://apify.com/minvaro/app-store-review-insights

## Input

`apps` (required): App Store URLs, numeric ids or app names. Optional: `countries` (two-letter codes or `top`), `maxReviewsPerCountry` (50 to 500), `minRating`, `maxRating`, `keywords`, `outputReviews`, `insightReport`, `onlyNewReviews`. Review items (`type: review`) carry appId, appName, country, rating, title, text, appVersion, date, userName, reviewId.

Example (`input.json`):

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

## Sample output item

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

## Run it

- Python: `python/example.py`
- Node.js: `node/example.js`
- curl: see the root README.
