# Minvaro tools in AI agent frameworks

Every example connects to the same remote MCP server (streamable HTTP):

```
https://mcp.apify.com/?tools=minvaro/ats-jobs-radar,minvaro/company-hiring-signals,minvaro/brand-name-domain-finder,minvaro/app-store-review-insights,minvaro/google-play-review-insights
Authorization: Bearer <APIFY_TOKEN>
```

Official MCP Registry name: `io.github.minvaro-hq/minvaro-web-data`. Each tool call starts an Actor run on your own Apify account and bills per result (pay per event). Get a token at https://console.apify.com/settings/integrations.

| Framework | File | Install |
|---|---|---|
| OpenAI Agents SDK | [openai-agents-sdk/minvaro_agent.py](openai-agents-sdk/minvaro_agent.py) | `pip install openai-agents` |
| LangChain / LangGraph | [langchain/minvaro_langchain.py](langchain/minvaro_langchain.py) | `pip install langchain-mcp-adapters langchain "langchain[openai]"` |
| LlamaIndex | [llamaindex/minvaro_llamaindex.py](llamaindex/minvaro_llamaindex.py) | `pip install llama-index llama-index-tools-mcp llama-index-llms-openai` |
| Google ADK | [google-adk/minvaro_agent/agent.py](google-adk/minvaro_agent/agent.py) | `pip install "google-adk[mcp]"`, then `adk web` in `google-adk/` |
| CrewAI | [crewai/minvaro_crew.py](crewai/minvaro_crew.py) | `pip install crewai "crewai-tools[mcp]"` |
| n8n AI Agent + MCP Client Tool | [../n8n/ai-agent-minvaro-mcp-client.json](../n8n/ai-agent-minvaro-mcp-client.json) | Import the JSON, add a Bearer Auth credential with your Apify token |

Tips for agents:
- Tool names are served as `minvaro--<actor-name>`.
- Actor runs can take one to a few minutes; the examples raise client timeouts to 300 s.
- Keep `maxResults` / `maxItems` small while testing; they cap the whole run.
- Without MCP you can call the same Actors over HTTP: `POST https://api.apify.com/v2/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items` (see ../openapi).
