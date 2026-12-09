#!/usr/bin/env python3
"""Part 4, Demo 2: Verifying Network Secrets vs. Environment Variables.

Demonstrates the security boundary in Antigravity Remote Agents:
  - Environment Variables (for example, APP_ENV=staging) live inside the cloud
    container shell and are readable via `os.environ`.
  - Network Secrets (for example, DEMO_API_TOKEN added under Project Settings >
    Environment > + Add secret) are NEVER exposed in `os.environ`. Antigravity's
    outbound proxy injects the secret header only on HTTPS requests to the
    allowed host you configured (for example, httpbin.org).

Usage:
  python3 02-secrets-and-env-check/check_outbound_config.py
  python3 02-secrets-and-env-check/check_outbound_config.py https://postman-echo.com/headers

Never prints or logs any Authorization header or secret value.
"""

import json
import os
import sys
from typing import Any, Dict
from urllib.parse import urlparse
import urllib.request

DEFAULT_TARGET_URL = "https://httpbin.org/headers"


def inspect_outbound_call(
    target_url: str,
    app_env: str,
    secret_name: str = "DEMO_API_TOKEN",
) -> Dict[str, Any]:
    """Calls target_url without attaching any token in code and reports proxy injection."""
    parsed = urlparse(target_url)
    if parsed.scheme not in ("https", "http"):
        raise ValueError(f"Unsupported URL scheme: {parsed.scheme!r}")
    if parsed.scheme == "http" and parsed.hostname not in ("127.0.0.1", "localhost"):
        raise ValueError("Plain HTTP is permitted only for localhost/127.0.0.1 tests.")

    secret_present_in_shell = secret_name in os.environ

    req = urllib.request.Request(
        target_url,
        headers={
            "Accept": "application/json",
            "User-Agent": "antigravity-remote-agents-demo/1.0",
            "X-App-Env": app_env,
        },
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


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    app_env = os.environ.get("APP_ENV", "(not set)")
    target_url = args[0] if args else os.environ.get("TARGET_API_URL", DEFAULT_TARGET_URL)
    report = inspect_outbound_call(target_url=target_url, app_env=app_env)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
