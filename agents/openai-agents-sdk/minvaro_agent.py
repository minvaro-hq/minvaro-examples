"""OpenAI Agents SDK + Minvaro MCP tools.

pip install openai-agents
export APIFY_TOKEN=...  OPENAI_API_KEY=...
python agents/openai-agents-sdk/minvaro_agent.py
"""
import asyncio
import sys
from pathlib import Path

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from minvaro_mcp import EXAMPLE_PROMPT, MINVARO_MCP_URL, auth_headers  # noqa: E402


async def main() -> None:
    async with MCPServerStreamableHttp(
        name="minvaro",
        params={"url": MINVARO_MCP_URL, "headers": auth_headers(), "timeout": 30},
        cache_tools_list=True,
        client_session_timeout_seconds=300,  # Actor runs can take a few minutes
    ) as server:
        tools = await server.list_tools()
        print("Tools:", [t.name for t in tools])
        agent = Agent(
            name="Web data analyst",
            instructions="Use the Minvaro tools for public web data. Always cite the source URL of each row.",
            mcp_servers=[server],
        )
        result = await Runner.run(agent, EXAMPLE_PROMPT)
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
