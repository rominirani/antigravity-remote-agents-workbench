# Repository Rules (AGENTS.md)

Remote Agents automatically load this file into every conversation attached to this repository.

## Engineering Guardrails
1. **Zero external dependencies:** Keep Python demos on the Python 3 standard library so they boot cleanly in any cloud sandbox without extra package installs.
2. **Bind local web servers to `127.0.0.1`:** Never bind development servers to `0.0.0.0`.
3. **Never hardcode secrets or log tokens:** Read non-secret settings from environment variables and rely on Antigravity Network Secrets for outbound API tokens.
4. **Mask PII in UI responses:** Never render full raw email addresses in HTML views or JSON API responses; mask the local part (for example, `p***@finserve.io`).
5. **Safe DOM updates only:** In vanilla JavaScript, build elements with `document.createElement()` and `textContent`. Never use `innerHTML`.
6. **Verify every change:** Run `python3 -m unittest discover -v` after editing any Python module and share the passing output.
