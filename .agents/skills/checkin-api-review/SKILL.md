---
name: checkin-api-review
description: Verifies the Event Check-In Dashboard API, unit tests, PII email masking, and safe DOM rendering before pushing changes.
---

# Check-In Dashboard Verification Skill

When asked to verify or fix the Event Check-In Dashboard (`01-cloud-preview-dashboard/`):

1. Confirm duplicate emails are deduplicated (keeping the first registration) and rows with `status == "Cancelled"` are excluded.
2. Confirm email addresses returned by `/api/summary` and shown in the UI are masked (for example, `p***@finserve.io`).
3. Confirm all frontend rendering uses `document.createElement()` and `textContent` (no `innerHTML`).
4. Run `python3 -m unittest discover -s 01-cloud-preview-dashboard -v` and verify all tests pass.
5. When the server is running on `http://127.0.0.1:8080`, verify `/api/summary` returns `confirmed_count: 7` and test all role filter buttons (`All`, `VIP`, `Speaker`, `General`) in the cloud browser with zero console errors.
