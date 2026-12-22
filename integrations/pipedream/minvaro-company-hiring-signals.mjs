// Pipedream action: Minvaro Company Hiring Signals (runs on your connected Apify account).
// Publish privately with the Pipedream CLI: pd publish minvaro-company-hiring-signals.mjs
import { axios } from "@pipedream/platform";

export default {
  key: "minvaro-company-hiring-signals",
  name: "Minvaro: Company Hiring Signals",
  description: "Open jobs, new jobs in 7 and 30 days, hiring momentum score and top functions per company website. Runs Actor minvaro/company-hiring-signals on your Apify account. [Store page](https://apify.com/minvaro/company-hiring-signals)",
  version: "0.1.0",
  type: "action",
  props: {
    apify: { type: "app", app: "apify" },
    companies: {
      type: "string[]",
      label: "Company websites",
      description: "For example `figma.com`, `notion.so`",
    },
    signalKeywords: {
      type: "string[]",
      label: "Signal keywords",
      description: "Optional keywords counted in job titles, for example `security`",
      optional: true,
    },
    maxTotalChargeUsd: {
      type: "string",
      label: "Max charge per run (USD)",
      description: "Hard spend cap passed to Apify",
      default: "0.50",
    },
  },
  async run({ $ }) {
    const items = await axios($, {
      method: "POST",
      url: "https://api.apify.com/v2/acts/minvaro~company-hiring-signals/run-sync-get-dataset-items",
      params: { timeout: 280, maxTotalChargeUsd: this.maxTotalChargeUsd, format: "json", clean: true },
      headers: { Authorization: `Bearer ${this.apify.$auth.api_token}` },
      data: { companies: this.companies, signalKeywords: this.signalKeywords || [], includeJobTitles: false },
      timeout: 300000,
    });
    $.export("$summary", `Hiring signals for ${items.length} companies`);
    return items;
  },
};
