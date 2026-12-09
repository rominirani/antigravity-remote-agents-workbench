"""Unit tests for Part 4, Demo 2 (Network Secrets vs. Environment Variables)."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import threading
import unittest

from check_outbound_config import inspect_outbound_call


class _MockProxyEchoHandler(BaseHTTPRequestHandler):
    """Simulates an upstream API behind Antigravity's outbound Network Secret proxy."""

    simulate_proxy_injection = True

    def do_GET(self) -> None:
        headers_seen = {k: "<redacted>" for k in self.headers.keys()}
        if self.simulate_proxy_injection:
            headers_seen["Authorization"] = "<injected-by-outbound-proxy>"
        body = json.dumps({"headers": headers_seen}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        return


class TestOutboundConfig(unittest.TestCase):

    def _run_with_mock_server(self, inject_secret: bool, app_env: str = "staging") -> dict:
        _MockProxyEchoHandler.simulate_proxy_injection = inject_secret
        server = ThreadingHTTPServer(("127.0.0.1", 0), _MockProxyEchoHandler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            return inspect_outbound_call(
                target_url=f"http://127.0.0.1:{port}/headers",
                app_env=app_env,
            )
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)

    def test_proxy_injects_secret_without_shell_exposure(self) -> None:
        os.environ.pop("DEMO_API_TOKEN", None)
        report = self._run_with_mock_server(inject_secret=True, app_env="staging")
        self.assertEqual(report["app_env"], "staging")
        self.assertFalse(report["secret_exposed_in_container_env"])
        self.assertTrue(report["authorization_header_seen_by_upstream"])

    def test_no_secret_sent_to_unconfigured_host(self) -> None:
        report = self._run_with_mock_server(inject_secret=False, app_env="staging")
        self.assertFalse(report["authorization_header_seen_by_upstream"])

    def test_rejects_plain_http_for_non_local_hosts(self) -> None:
        with self.assertRaises(ValueError):
            inspect_outbound_call("http://example.com/headers", app_env="staging")


if __name__ == "__main__":
    unittest.main()
