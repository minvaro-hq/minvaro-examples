"""Google ADK + Minvaro MCP tools.

pip install "google-adk[mcp]"
export APIFY_TOKEN=...  GOOGLE_API_KEY=...
cd agents/google-adk && adk web   # then pick minvaro_agent
"""
import os

from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

MINVARO_MCP_URL = os.getenv("MINVARO_MCP_URL", "https://mcp.apify.com/?tools=minvaro/ats-jobs-radar,minvaro/company-hiring-signals,minvaro/brand-name-domain-finder,minvaro/app-store-review-insights,minvaro/google-play-review-insights")

root_agent = LlmAgent(
    model="gemini-flash-latest",
    name="minvaro_agent",
    instruction=(
        "Use the Minvaro tools for public web data: open jobs from company career boards, "
        "hiring signals, app store reviews and domain checks. Cite the source URL of each row."
    ),
    tools=[
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url=MINVARO_MCP_URL,
                headers={"Authorization": f"Bearer {os.getenv('APIFY_TOKEN', '')}"},
                timeout=30,
                sse_read_timeout=300,
            )
        )
    ],
)
