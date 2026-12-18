# Install Minvaro web data tools (for AI coding agents such as Cline)

Minvaro is a remote MCP server. Nothing to clone, build or run locally: the tools are Apify Actors served by the hosted Apify MCP server.

## Steps

1. Add this entry to the MCP settings file of the client (for Cline: `cline_mcp_settings.json`, under `mcpServers`):

```json
{
  "mcpServers": {
    "minvaro": {
      "type": "streamableHttp",
      "url": "https://mcp.apify.com/?tools=minvaro/ats-jobs-radar,minvaro/company-hiring-signals,minvaro/brand-name-domain-finder,minvaro/app-store-review-insights,minvaro/google-play-review-insights,minvaro/shopify-price-monitor,minvaro/website-contact-enrichment",
      "headers": { "Authorization": "Bearer ${APIFY_TOKEN}" }
    }
  }
}
```

2. Ask the user for an Apify API token (free account, https://console.apify.com/settings/integrations) and put it in place of `${APIFY_TOKEN}`. Never print the token in chat or logs. Clients with MCP OAuth can drop the `headers` block and sign in to Apify in the browser instead.
3. Reload the MCP servers. The client lists tools named `minvaro--<tool-name>` (5 public today: ats-jobs-radar, company-hiring-signals, brand-name-domain-finder, app-store-review-insights, google-play-review-insights).
4. Test with: "Use minvaro--ats-jobs-radar to list 2 open jobs at stripe." The call returns a dataset id; read rows with `get-dataset-items`.

## Notes

- Runs are billed to the user's Apify account with pay-per-event prices shown on each Store page (for example USD 0.0015 per job). Cap a run with `maxTotalChargeUsd` in `callOptions`.
- Agents without an Apify account can buy a prepaid, spend-capped token at https://agi.apify.com/AGENTS.md (x402, MPP, card or Skyfire, minimum USD 1).
- VS Code: [Install in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522minvaro%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fmcp.apify.com%252F%253Ftools%253Dminvaro%252Fats-jobs-radar%252Cminvaro%252Fcompany-hiring-signals%252Cminvaro%252Fbrand-name-domain-finder%252Cminvaro%252Fapp-store-review-insights%252Cminvaro%252Fgoogle-play-review-insights%252Cminvaro%252Fshopify-price-monitor%252Cminvaro%252Fwebsite-contact-enrichment%2522%257D) (OAuth, no token in the link).
- Registry entry: `io.github.minvaro-hq/minvaro-web-data`. Details: https://minvaro-hq.github.io/agents.md
