#!/usr/bin/env python3
"""Part 4, Demo 2: Verifying Network Secrets vs. Environment Variables.

Demonstrates the key security boundary in Antigravity Remote Agents:
  - Regular Environment Variables (e.g., APP_ENV, TARGET_API_URL) are readable
    inside the cloud container shell.
  - Network Secrets (e.g., an API token configured under Project Settings >
    Environment > + Add secret) are NEVER exposed in `os.environ`. Instead,
    Antigravity's outbound proxy injects the secret header only on requests
    going to the allowed host you configured.

Never prints or logs any Authorization header or secret value.
"""

import json
import os
from typing import Any, Dict
from urllib.parse import urlparse
import urllib.request

DEFAULT_TARGET_URL = "https://httpbin.org/headers"


def inspect_outbound_call(
    target_url: str,
    app_env: str,
    forbidden_secret_env: str = "PARTNER_API_TOKEN",
) -> Dict[str, Any]:
    """Calls target_url without attaching any token in code and reports proxy injection."""
    parsed = urlparse(target_url)
    if parsed.scheme not in ("https", "http"):
        raise ValueError(f"Unsupported URL scheme: {parsed.scheme!r}")
    if parsed.scheme == "http" and parsed.hostname not in ("127.0.0.1", "localhost"):
        raise ValueError("Plain HTTP is permitted only for localhost/127.0.0.1 tests.")

    secret_present_in_shell = forbidden_secret_env in os.environ

    req = urllib.request.Request(
        target_url,
        headers={"Accept": "application/json", "X-App-Env": app_env},
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    # Inspect only header NAMES (never read or log token values).
    received_headers = {k.lower() for k in payload.get("headers", {}).keys()}
    proxy_injected_auth = "authorization" in received_headers

    return {
        "app_env": app_env,
        "target_host": parsed.netloc,
        "secret_exposed_in_container_env": secret_present_in_shell,
        "authorization_header_seen_by_upstream": proxy_injected_auth,
    }


def main() -> int:
    app_env = os.environ.get("APP_ENV", "staging")
    target_url = os.environ.get("TARGET_API_URL", DEFAULT_TARGET_URL)
    report = inspect_outbound_call(target_url=target_url, app_env=app_env)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
