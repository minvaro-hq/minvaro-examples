"""Shared settings for the Minvaro MCP examples.

The server is the hosted Apify MCP server with the Minvaro tools pinned.
Official MCP Registry name: io.github.minvaro-hq/minvaro-web-data
Runs bill your own Apify account per result (pay per event).
"""
import os

MINVARO_MCP_URL = os.getenv("MINVARO_MCP_URL", "https://mcp.apify.com/?tools=minvaro/ats-jobs-radar,minvaro/company-hiring-signals,minvaro/brand-name-domain-finder,minvaro/app-store-review-insights,minvaro/google-play-review-insights")


def auth_headers() -> dict:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN (https://console.apify.com/settings/integrations)")
    return {"Authorization": f"Bearer {token}"}


EXAMPLE_PROMPT = (
    "List the jobs posted in the last 7 days at stripe.com and figma.com that mention "
    "data engineer. Use postedWithinDays 7 and maxResults 50. Return title, company, "
    "location and the link to each posting."
)
