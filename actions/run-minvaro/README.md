# GitHub Action: Run Minvaro web data tool

Run a Minvaro tool from any GitHub Actions workflow and get the results as a JSON file: open jobs from company ATS boards, company hiring signals, app reviews or domain availability. Runs go to your own Apify account (free plan includes USD 5 of usage a month) and are capped by `max-total-charge-usd`.

```yaml
name: Weekly hiring signals
on:
  schedule: [{ cron: "0 10 * * 1" }]
  workflow_dispatch:
jobs:
  signals:
    runs-on: ubuntu-latest
    steps:
      - uses: minvaro-hq/minvaro-examples/actions/run-minvaro@main
        id: mv
        with:
          tool: company-hiring-signals
          input: '{"companies": ["figma.com", "notion.so", "linear.app"]}'
          apify-token: ${{ secrets.APIFY_TOKEN }}
          max-total-charge-usd: "0.10"
      - run: jq '.[] | {company, openJobs, newJobsLast7Days, hiringMomentumScore}' "${{ steps.mv.outputs.items-file }}"
      - uses: actions/upload-artifact@v4
        with: { name: hiring-signals, path: "${{ steps.mv.outputs.items-file }}" }
```

| Input | Required | Default | Notes |
|---|---|---|---|
| `tool` | yes | | `ats-jobs-radar`, `company-hiring-signals`, `app-store-review-insights`, `google-play-review-insights`, `brand-name-domain-finder` |
| `input` | yes | | JSON object, same as the tool's `input.json` in this repo |
| `apify-token` | yes | | From a repository secret; a [scoped token](https://docs.apify.com/account/api-tokens/limited-permissions) with Run on these Actors is enough |
| `max-total-charge-usd` | no | `0.50` | Hard cap per run |
| `timeout-seconds` | no | `280` | Synchronous endpoint limit is 300 s |
| `output-file` | no | `minvaro-results.json` | |

Outputs: `items-file`, `count`. Prices per result are on each tool's [Apify Store page](https://apify.com/minvaro?utm_source=github&utm_medium=action&utm_campaign=run-minvaro).
