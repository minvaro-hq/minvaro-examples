// Pipedream action: Minvaro ATS Jobs Radar (runs on your connected Apify account).
import { axios } from "@pipedream/platform";

export default {
  key: "minvaro-ats-jobs",
  name: "Minvaro: Open Jobs from Company ATS Boards",
  description: "Every open job from Greenhouse, Lever, Ashby, Workable, Recruitee and SmartRecruiters boards, with a new-jobs-only monitor mode. Runs Actor minvaro/ats-jobs-radar on your Apify account. [Store page](https://apify.com/minvaro/ats-jobs-radar)",
  version: "0.1.0",
  type: "action",
  props: {
    apify: { type: "app", app: "apify" },
    companies: {
      type: "string[]",
      label: "Companies",
      description: "Websites, ATS slugs or board URLs, for example `stripe`, `figma.com`",
    },
    keywords: { type: "string[]", label: "Title keywords", optional: true },
    onlyNewJobs: {
      type: "boolean",
      label: "Only new jobs since last run",
      default: false,
    },
    maxResults: { type: "integer", label: "Max results", default: 200 },
    maxTotalChargeUsd: { type: "string", label: "Max charge per run (USD)", default: "0.50" },
  },
  async run({ $ }) {
    const items = await axios($, {
      method: "POST",
      url: "https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items",
      params: { timeout: 280, maxTotalChargeUsd: this.maxTotalChargeUsd, format: "json", clean: true },
      headers: { Authorization: `Bearer ${this.apify.$auth.api_token}` },
      data: {
        companies: this.companies,
        keywords: this.keywords || [],
        onlyNewJobs: this.onlyNewJobs,
        includeDescription: false,
        maxResults: this.maxResults,
      },
      timeout: 300000,
    });
    $.export("$summary", `${items.length} open jobs`);
    return items;
  },
};
