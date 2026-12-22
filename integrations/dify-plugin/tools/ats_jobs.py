from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._apify import run_actor, split_list


class AtsJobsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        items = run_actor(
            self.runtime.credentials["apify_token"],
            "ats-jobs-radar",
            {
                "companies": split_list(tool_parameters.get("companies")),
                "keywords": split_list(tool_parameters.get("keywords")),
                "includeDescription": False,
                "maxResults": int(tool_parameters.get("max_results") or 100),
            },
            float(tool_parameters.get("max_charge_usd") or 0.5),
        )
        yield self.create_json_message({"jobs": items})
        yield self.create_text_message(f"{len(items)} open jobs found")
