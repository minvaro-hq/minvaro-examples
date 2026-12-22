from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._apify import run_actor, split_list


class DomainAvailabilityTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        items = run_actor(
            self.runtime.credentials["apify_token"],
            "brand-name-domain-finder",
            {
                "names": split_list(tool_parameters.get("names")),
                "tlds": split_list(tool_parameters.get("tlds") or "com, io, ai"),
                "maxGeneratedNames": 0,
            },
            float(tool_parameters.get("max_charge_usd") or 0.5),
        )
        yield self.create_json_message({"domains": items})
        yield self.create_text_message(f"{len(items)} domains checked")
