"""CrewAI + Minvaro MCP tools.

pip install crewai "crewai-tools[mcp]"
export APIFY_TOKEN=...  OPENAI_API_KEY=...
python agents/crewai/minvaro_crew.py
"""
import sys
from pathlib import Path

from crewai import Agent, Crew, Process, Task
from crewai_tools import MCPServerAdapter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from minvaro_mcp import EXAMPLE_PROMPT, MINVARO_MCP_URL, auth_headers  # noqa: E402

server_params = {"url": MINVARO_MCP_URL, "transport": "streamable-http", "headers": auth_headers()}

with MCPServerAdapter(server_params) as tools:
    print("Tools:", [t.name for t in tools])
    analyst = Agent(
        role="Web data analyst",
        goal="Answer questions with public web data from the Minvaro tools",
        backstory="You pull structured data and always cite the source URL of each row.",
        tools=tools,
    )
    task = Task(description=EXAMPLE_PROMPT, expected_output="A table with title, company, location and URL.", agent=analyst)
    print(Crew(agents=[analyst], tasks=[task], process=Process.sequential).kickoff())
