---
name: static-site-review
description: Verifies the static workshop page on http://127.0.0.1:8080 for updated copy, working button behavior, safe DOM code, and zero browser console errors.
---

# Static Site Verification Skill

When asked to review or fix the static page in `01-static-site/`:

1. Confirm `01-static-site/index.html` keeps its strict `Content-Security-Policy` meta tag and has no inline scripts.
2. Confirm `01-static-site/app.js` uses `textContent` and `classList` (no `innerHTML`).
3. Ensure the static web server is running on `http://127.0.0.1:8080` (`python3 -m http.server 8080 --directory 01-static-site --bind 127.0.0.1`).
4. Open `http://127.0.0.1:8080` in the cloud browser, click **Show Catering Menu**, confirm the lunch counts display cleanly, and confirm zero browser console errors.
