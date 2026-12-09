"""Unit tests for Part 4, Demo 1 (Event Check-In & Catering Dashboard)."""

import json
import os
import threading
import unittest
import urllib.request

if os.environ.get("TEST_FIXED") == "1":
    import app_fixed as target_app
else:
    import app as target_app


class TestCheckInDashboard(unittest.TestCase):

    def test_confirmed_headcount_dedup_and_cancelled(self) -> None:
        summary = target_app.load_summary()
        self.assertEqual(summary["confirmed_count"], 7)
        self.assertEqual(summary["duplicates_removed"], 1)
        self.assertEqual(summary["cancelled_excluded"], 1)
        self.assertEqual(
            summary["dietary_counts"],
            {"Gluten-Free": 1, "Standard": 3, "Vegan": 1, "Vegetarian": 2},
        )

    def test_emails_are_masked_for_pii_safety(self) -> None:
        summary = target_app.load_summary()
        for attendee in summary["attendees"]:
            self.assertIn("***@", attendee["masked_email"])
            self.assertNotIn("priya.sharma@", attendee["masked_email"])

    def test_frontend_role_filter_is_case_insensitive(self) -> None:
        html = target_app.render_dashboard_html("testnonce123")
        self.assertNotIn("role.toUpperCase()", html)
        self.assertNotIn("innerHTML", html)
        self.assertIn("toLowerCase()", html)

    def test_live_http_endpoints_and_security_headers(self) -> None:
        server = target_app.create_server("127.0.0.1", 0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/summary", timeout=5) as resp:
                self.assertEqual(resp.status, 200)
                self.assertEqual(resp.headers.get("X-Content-Type-Options"), "nosniff")
                self.assertEqual(resp.headers.get("Cache-Control"), "no-store")
                data = json.loads(resp.read().decode("utf-8"))
                self.assertEqual(data["confirmed_count"], 7)

            with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5) as resp:
                self.assertEqual(resp.status, 200)
                csp = resp.headers.get("Content-Security-Policy", "")
                self.assertIn("nonce-", csp)
                self.assertNotIn("unsafe-inline", csp)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main()
