#!/usr/bin/env python3
"""Part 4, Demo 1 (Starter): Event Check-In & Catering Dashboard on 127.0.0.1:8080.

Zero-dependency Python standard-library web app designed to test Antigravity
Remote Agents' new Cloud Workbench:
  - Auto-started via `.agents/environment.json`
  - Inspected via the Interactive Terminal (`curl http://127.0.0.1:8080/api/summary`)
  - Previewed live in desktop web (`antigravity.google.com`)
  - Tested visually by the Built-in Cloud Browser Agent

Intentional starter bugs for the Remote Agent to catch and fix:
  1. `load_summary()` does not remove duplicate emails or exclude Cancelled rows,
     reporting 9 confirmed attendees instead of 7.
  2. The frontend role filter compares `row.ticket_type` against `role.toUpperCase()`,
     causing the `Speaker` and `General` filter buttons to show 0 rows.

TODO(security): Authentication, RBAC, and API rate limiting are intentionally omitted
because this is a read-only local/sandbox tutorial demo bound strictly to 127.0.0.1.
"""

from collections import Counter
import csv
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import secrets
from typing import Any, Dict, List

HOST = "127.0.0.1"
PORT = int(os.environ.get("PORT", "8080"))
DATA_FILE = Path(__file__).resolve().parent / "workshop_registrations.csv"


def mask_email(email: str) -> str:
    """Masks an email address so raw PII is never surfaced in API responses or UI."""
    clean = email.strip()
    if "@" not in clean:
        return "***"
    local, domain = clean.split("@", 1)
    prefix = local[:1] if local else "*"
    return f"{prefix}***@{domain}"


def load_summary(csv_path: Path = DATA_FILE) -> Dict[str, Any]:
    """Reads workshop_registrations.csv and computes check-in and dietary totals."""
    attendees: List[Dict[str, str]] = []
    duplicates_removed = 0
    cancelled_excluded = 0

    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            # BUG 1: Does not exclude Cancelled registrations or deduplicate emails!
            attendees.append(
                {
                    "registration_id": row["registration_id"].strip(),
                    "full_name": row["full_name"].strip(),
                    "masked_email": mask_email(row["email"]),
                    "company": row["company"].strip(),
                    "ticket_type": row["ticket_type"].strip(),
                    "status": row["status"].strip(),
                    "dietary_preference": row["dietary_preference"].strip(),
                }
            )

    dietary_counts = dict(sorted(Counter(a["dietary_preference"] for a in attendees).items()))
    role_counts = dict(sorted(Counter(a["ticket_type"] for a in attendees).items()))

    return {
        "confirmed_count": len(attendees),
        "duplicates_removed": duplicates_removed,
        "cancelled_excluded": cancelled_excluded,
        "dietary_counts": dietary_counts,
        "role_counts": role_counts,
        "attendees": attendees,
    }


def render_dashboard_html(nonce: str) -> str:
    """Returns a strict-CSP HTML page using safe DOM creation (zero innerHTML)."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Workshop Check-In &amp; Catering Dashboard</title>
  <style nonce="{nonce}">
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: #f8fafc;
      color: #0f172a;
      margin: 0;
      padding: 32px 20px;
    }}
    .wrap {{ max-width: 920px; margin: 0 auto; }}
    h1 {{ margin: 0 0 6px; font-size: 28px; }}
    .subtitle {{ color: #475569; margin: 0 0 24px; }}
    .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 14px; margin-bottom: 24px; }}
    .card {{ background: #ffffff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 16px; }}
    .card-label {{ font-size: 13px; color: #64748b; text-transform: uppercase; letter-spacing: 0.04em; }}
    .card-value {{ font-size: 32px; font-weight: 700; margin-top: 6px; color: #1d4ed8; }}
    .section {{ background: #ffffff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 20px; margin-bottom: 20px; }}
    .filters {{ display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 16px; }}
    .filter-btn {{
      border: 1px solid #cbd5e1; background: #ffffff; color: #1e293b;
      padding: 8px 14px; border-radius: 999px; cursor: pointer; font-size: 14px; font-weight: 500;
    }}
    .filter-btn.active {{ background: #1d4ed8; color: #ffffff; border-color: #1d4ed8; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
    th, td {{ text-align: left; padding: 10px 12px; border-bottom: 1px solid #e2e8f0; }}
    th {{ color: #475569; font-weight: 600; background: #f8fafc; }}
    .pill {{ display: inline-block; padding: 2px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; background: #e0f2fe; color: #0369a1; }}
    .dietary-list {{ display: flex; gap: 12px; flex-wrap: wrap; }}
    .dietary-chip {{ background: #f1f5f9; border-radius: 8px; padding: 8px 12px; font-size: 14px; }}
  </style>
</head>
<body>
  <div class="wrap">
    <h1>Workshop Check-In &amp; Catering Dashboard</h1>
    <p class="subtitle">Live summary from <code>workshop_registrations.csv</code> running inside Antigravity Remote Agents.</p>

    <div class="cards">
      <div class="card">
        <div class="card-label">Confirmed Attendees</div>
        <div class="card-value" id="confirmed-count">-</div>
      </div>
      <div class="card">
        <div class="card-label">Duplicates Removed</div>
        <div class="card-value" id="duplicates-removed">-</div>
      </div>
      <div class="card">
        <div class="card-label">Cancelled Excluded</div>
        <div class="card-value" id="cancelled-excluded">-</div>
      </div>
    </div>

    <div class="section">
      <h2>Catering Dietary Breakdown</h2>
      <div class="dietary-list" id="dietary-list"></div>
    </div>

    <div class="section">
      <h2>Attendee Check-In Roster (<span id="visible-count">0</span> shown)</h2>
      <div class="filters" id="filter-bar">
        <button type="button" class="filter-btn active" data-role="All">All</button>
        <button type="button" class="filter-btn" data-role="VIP">VIP</button>
        <button type="button" class="filter-btn" data-role="Speaker">Speaker</button>
        <button type="button" class="filter-btn" data-role="General">General</button>
      </div>
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Email (Masked)</th>
            <th>Company</th>
            <th>Role</th>
            <th>Dietary</th>
          </tr>
        </thead>
        <tbody id="attendee-rows"></tbody>
      </table>
    </div>
  </div>

  <script nonce="{nonce}">
    let allAttendees = [];
    let activeRole = "All";

    function renderAttendees(role) {{
      activeRole = role;
      const tbody = document.getElementById("attendee-rows");
      tbody.replaceChildren();

      // BUG 2: Uppercases role ("SPEAKER", "GENERAL"), breaking exact match against "Speaker" / "General"!
      const filtered = role === "All"
        ? allAttendees
        : allAttendees.filter((row) => row.ticket_type === role.toUpperCase());

      document.getElementById("visible-count").textContent = String(filtered.length);

      for (const row of filtered) {{
        const tr = document.createElement("tr");
        const cells = [
          row.registration_id,
          row.full_name,
          row.masked_email,
          row.company,
          row.ticket_type,
          row.dietary_preference,
        ];
        cells.forEach((value, idx) => {{
          const td = document.createElement("td");
          if (idx === 4) {{
            const span = document.createElement("span");
            span.className = "pill";
            span.textContent = value;
            td.appendChild(span);
          }} else {{
            td.textContent = value;
          }}
          tr.appendChild(td);
        }});
        tbody.appendChild(tr);
      }}
    }}

    function renderDietary(counts) {{
      const list = document.getElementById("dietary-list");
      list.replaceChildren();
      for (const [label, count] of Object.entries(counts)) {{
        const chip = document.createElement("div");
        chip.className = "dietary-chip";
        chip.textContent = label + ": " + count;
        list.appendChild(chip);
      }}
    }}

    document.getElementById("filter-bar").addEventListener("click", (event) => {{
      const btn = event.target.closest("button[data-role]");
      if (!btn) return;
      document.querySelectorAll(".filter-btn").forEach((el) => el.classList.remove("active"));
      btn.classList.add("active");
      renderAttendees(btn.getAttribute("data-role"));
    }});

    fetch("/api/summary")
      .then((res) => res.json())
      .then((data) => {{
        document.getElementById("confirmed-count").textContent = String(data.confirmed_count);
        document.getElementById("duplicates-removed").textContent = String(data.duplicates_removed);
        document.getElementById("cancelled-excluded").textContent = String(data.cancelled_excluded);
        allAttendees = data.attendees || [];
        renderDietary(data.dietary_counts || {{}});
        renderAttendees("All");
      }});
  </script>
</body>
</html>
"""


class DashboardHandler(BaseHTTPRequestHandler):
    """Read-only HTTP handler serving the dashboard HTML and JSON summary."""

    def _send_security_headers(self, nonce: str = "") -> None:
        csp = (
            f"default-src 'self'; script-src 'self' 'nonce-{nonce}'; "
            f"style-src 'self' 'nonce-{nonce}'; object-src 'none'; frame-ancestors 'self'"
            if nonce
            else "default-src 'none'; frame-ancestors 'none'"
        )
        self.send_header("Content-Security-Policy", csp)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "SAMEORIGIN")
        self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        self.send_header("Cache-Control", "no-store")

    def do_GET(self) -> None:
        if self.path == "/":
            nonce = secrets.token_urlsafe(16)
            body = render_dashboard_html(nonce).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self._send_security_headers(nonce)
            self.end_headers()
            self.wfile.write(body)
            return

        if self.path == "/api/summary":
            payload = json.dumps(load_summary(), indent=2).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self._send_security_headers()
            self.end_headers()
            self.wfile.write(payload)
            return

        body = b'{"error": "Not found"}'
        self.send_response(404)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self._send_security_headers()
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: Any) -> None:
        return


def create_server(host: str = HOST, port: int = PORT) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), DashboardHandler)


if __name__ == "__main__":
    server = create_server()
    print(f"Event Check-In Dashboard running at http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
