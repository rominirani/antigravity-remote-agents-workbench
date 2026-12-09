# Antigravity Remote Agents: Cloud Workbench Companion Repo (Part 4)

![Antigravity Remote Agents: The Cloud Workbench](assets/part-4-cloud-workbench-hero.png)

Zero-setup Python starter repository for **Part 4** of the **Working Remotely with Google Antigravity** series: *Inside the New Remote Agents Cloud Workbench*.

Attach this GitHub repository to a Remote Project in [Google Antigravity](https://antigravity.google.com) to try out the expanded Remote Agents workbench right away (auto-booting `localhost:8080` via `.agents/environment.json`, Interactive Terminal, Live App Preview, Built-in Cloud Browser Agent, Git Source Control, Network Secrets, `AGENTS.md`, `.agents/skills`, Personal Skill upload, `/automation`, `/swarm`, and `agy --remote-agent`).

## Series Links
- **Part 1:** [Remote Control vs. Remote Agents & Your First "Hello World"](https://medium.com/google-cloud/working-remotely-with-google-antigravity-the-complete-3-part-guide-to-remote-control-remote-05a2703b245e)
- **Part 2:** [3 Practical Use Cases for Remote Control](https://medium.com/google-cloud/working-remotely-with-antigravity-part-2-3-practical-use-cases-for-remote-control-cdb92f8dc439)
- **Part 3:** [3 Practical Use Cases for Remote Agents](https://medium.com/google-cloud/working-remotely-with-antigravity-part-3-3-practical-use-cases-for-remote-agents-934352673c5c)
- **Part 4:** *Inside the New Remote Agents Cloud Workbench (link coming as soon as published on Medium)*

## Repository Layout

```text
.
├── .agents/
│   ├── environment.json                     # Auto-starts the dashboard on http://127.0.0.1:8080
│   └── skills/
│       └── checkin-api-review/SKILL.md      # Repo skill loaded automatically in Remote Agents
├── AGENTS.md                                # Repo rules loaded automatically in Remote Agents
├── 01-cloud-preview-dashboard/
│   ├── workshop_registrations.csv           # 9-row workshop CSV (1 duplicate + 1 cancelled -> 7 confirmed)
│   ├── app.py                               # Buggy starter web dashboard (Python stdlib only)
│   ├── app_fixed.py                         # Verified fixed reference implementation (TEST_FIXED=1)
│   └── test_app.py                          # 4 unit tests (dedup, masking, filter, live HTTP & CSP)
├── 02-secrets-and-env-check/
│   ├── check_outbound_config.py             # Verifies Network Secrets proxy injection vs. Environment Variables
│   └── test_outbound_config.py              # 3 unit tests with a local 127.0.0.1 mock echo server
├── 03-personal-skill-upload/
│   └── release-readiness-checklist/SKILL.md # Standalone 4 KB skill folder to upload in Customizations > Skills
└── assets/                                  # Editorial diagrams & verified dashboard preview screenshot
```

## Prerequisites
- **Zero external packages required:** Everything uses the Python 3 standard library only (no `pip install` or `npm install`).
- **For Remote Agents:** A personal Google Account on **Google AI Pro** or **Google AI Ultra** at [antigravity.google.com](https://antigravity.google.com) (or Antigravity App / Antigravity CLI `agy` v1.4.12+).

## Quickstart

### 1. Try It in Antigravity Remote Agents
1. Open [antigravity.google.com](https://antigravity.google.com) (or the Antigravity Desktop App) and open the project selector in the message box.
2. Choose **Remote > GitHub Repositories** and select this repository.
3. Because `.agents/environment.json` sits at the repo root, Remote Agents automatically starts `01-cloud-preview-dashboard/app.py` on `http://127.0.0.1:8080`, loads `AGENTS.md`, and loads `.agents/skills/checkin-api-review/SKILL.md`.
4. Open **Terminal** in the Overview panel to run `curl -s http://127.0.0.1:8080/api/summary`, open the **Live App Preview**, ask the agent to fix both bugs and test with the cloud browser, and inspect the diff in the **Review** pane.

### 2. Verify Locally (Optional)

```bash
# Demo 1: Starter intentionally fails 3 of 4 tests
python3 -m unittest discover -s 01-cloud-preview-dashboard -v

# Demo 1: Verified fixed reference passes all 4 tests
TEST_FIXED=1 python3 -m unittest discover -s 01-cloud-preview-dashboard -v

# Demo 1: Run the dashboard locally on http://127.0.0.1:8080
python3 01-cloud-preview-dashboard/app.py

# Demo 2: Verify Network Secrets vs. Environment Variables tests
python3 -m unittest discover -s 02-secrets-and-env-check -v
```

## Disclaimer
The web server in `01-cloud-preview-dashboard/` is a local/sandbox tutorial demo bound strictly to `127.0.0.1` and omits production authentication and rate limiting on purpose. Do not deploy it directly to a public endpoint without adding authentication and access controls.
