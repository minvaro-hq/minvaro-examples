from typing import Any

import requests
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class MinvaroProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        token = credentials.get("apify_token") or ""
        try:
            r = requests.get(
                "https://api.apify.com/v2/users/me",
                headers={"Authorization": f"Bearer {token}"},
                timeout=20,
            )
        except requests.RequestException as e:
            raise ToolProviderCredentialValidationError(f"Apify not reachable: {e}") from e
        if r.status_code != 200:
            raise ToolProviderCredentialValidationError("Invalid Apify API token")
