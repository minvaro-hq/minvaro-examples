from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._apify import run_actor, split_list


class CompanyHiringSignalsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        items = run_actor(
            self.runtime.credentials["apify_token"],
            "company-hiring-signals",
            {
                "companies": split_list(tool_parameters.get("companies")),
                "signalKeywords": split_list(tool_parameters.get("signal_keywords")),
                "includeJobTitles": False,
            },
            float(tool_parameters.get("max_charge_usd") or 0.5),
        )
        yield self.create_json_message({"companies": items})
        lines = [
            f"{i.get('company')}: {i.get('openJobs')} open jobs, {i.get('newJobsLast7Days')} new in 7 days, momentum {i.get('hiringMomentumScore')}"
            for i in items
        ]
        yield self.create_text_message("\n".join(lines) or "No results")
