"""LangChain / LangGraph + Minvaro MCP tools (langchain-mcp-adapters).

pip install langchain-mcp-adapters langchain "langchain[openai]"
export APIFY_TOKEN=...  OPENAI_API_KEY=...
python agents/langchain/minvaro_langchain.py

Alternative without MCP: langchain-apify's ApifyActorsTool("minvaro/ats-jobs-radar").
"""
import asyncio
import sys
from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from minvaro_mcp import EXAMPLE_PROMPT, MINVARO_MCP_URL, auth_headers  # noqa: E402


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "minvaro": {
                "transport": "streamable_http",
                "url": MINVARO_MCP_URL,
                "headers": auth_headers(),
            }
        }
    )
    tools = await client.get_tools()
    print("Tools:", [t.name for t in tools])

    from langchain.agents import create_agent  # LangChain v1

    agent = create_agent("openai:gpt-4.1-mini", tools)
    result = await agent.ainvoke({"messages": [{"role": "user", "content": EXAMPLE_PROMPT}]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
