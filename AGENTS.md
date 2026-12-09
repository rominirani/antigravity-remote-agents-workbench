# Repository Rules (AGENTS.md)

Remote Agents automatically load this file into every conversation attached to this repository.

## Engineering Guardrails
1. **Keep demos zero-setup:** Stick to plain static HTML/CSS/JS and the Python 3 standard library so everything runs cleanly in any cloud sandbox without extra package installs.
2. **Bind local web servers to `127.0.0.1`:** Always pass `--bind 127.0.0.1` when starting `python3 -m http.server` or local test servers. Never bind to `0.0.0.0`.
3. **Never hardcode secrets or log tokens:** Read non-secret settings from environment variables and rely on Antigravity Network Secrets for outbound API tokens.
4. **Safe DOM updates only:** In vanilla JavaScript, update UI text with `textContent` and `classList`. Never use `innerHTML`.
5. **Verify before pushing:** Test web UI changes in the built-in browser for zero console errors and run `python3 -m unittest discover -s 02-secrets-and-env-check -v` after editing Python scripts.
