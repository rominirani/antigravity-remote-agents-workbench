---
name: release-readiness-checklist
description: Runs a short pre-push release readiness check covering tests, hardcoded secret scans, localhost bindings, and concise PR summary notes.
---

# Personal Release Readiness Checklist

Use this checklist before committing or pushing code in any remote conversation:

1. **Test Proof:** Run any unit tests in the repository (for example, `python3 -m unittest discover -s 02-secrets-and-env-check -v`) and include the exact pass/fail summary.
2. **Secret Hygiene:** Scan modified files to ensure no API keys, Bearer tokens, or `.env` values are hardcoded. Confirm external API tokens use Antigravity Network Secrets rather than container files.
3. **Server & Security Check:** Verify dev servers bind to `127.0.0.1`, HTML pages keep a strict `Content-Security-Policy` meta tag, and no unsafe DOM sinks (`innerHTML`) were introduced.
4. **Release Summary:** Output a crisp 4-bullet summary (What Changed, Proof of Tests, Risks Checked, Ready to Push: Yes/No) ready to paste into a pull request description.
