"""Shared helper: run a Minvaro Actor synchronously on the user's Apify account."""
from typing import Any

import requests

API = "https://api.apify.com/v2/acts/minvaro~{actor}/run-sync-get-dataset-items"


def split_list(value: Any) -> list[str]:
    if not value:
        return []
    if isinstance(value, list):
        return [str(v).strip() for v in value if str(v).strip()]
    return [s.strip() for s in str(value).replace("\n", ",").split(",") if s.strip()]


def run_actor(token: str, actor: str, run_input: dict, max_charge: float) -> list[dict]:
    r = requests.post(
        API.format(actor=actor),
        params={"timeout": 280, "maxTotalChargeUsd": max_charge, "format": "json", "clean": "true"},
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json=run_input,
        timeout=310,
    )
    if r.status_code >= 300:
        raise RuntimeError(f"Apify returned HTTP {r.status_code}: {r.text[:300]}")
    data = r.json()
    return data if isinstance(data, list) else []
