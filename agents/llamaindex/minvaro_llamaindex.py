"""LlamaIndex + Minvaro MCP tools (llama-index-tools-mcp).

pip install llama-index llama-index-tools-mcp llama-index-llms-openai
export APIFY_TOKEN=...  OPENAI_API_KEY=...
python agents/llamaindex/minvaro_llamaindex.py
"""
import asyncio
import sys
from pathlib import Path

from llama_index.tools.mcp import BasicMCPClient, McpToolSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from minvaro_mcp import EXAMPLE_PROMPT, MINVARO_MCP_URL, auth_headers  # noqa: E402


async def main() -> None:
    client = BasicMCPClient(MINVARO_MCP_URL, headers=auth_headers(), timeout=300)
    tools = await McpToolSpec(client=client).to_tool_list_async()
    print("Tools:", [t.metadata.name for t in tools])

    from llama_index.core.agent.workflow import FunctionAgent
    from llama_index.llms.openai import OpenAI

    agent = FunctionAgent(tools=tools, llm=OpenAI(model="gpt-4.1-mini"),
                          system_prompt="Use the Minvaro tools for public web data and cite source URLs.")
    print(await agent.run(EXAMPLE_PROMPT))


if __name__ == "__main__":
    asyncio.run(main())
