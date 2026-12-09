# Antigravity Remote Agents: Cloud Workbench Companion Repo (Part 4)

![Antigravity Remote Agents: The Cloud Workbench](assets/part-4-cloud-workbench-hero.png)

Zero-setup starter repository for **Part 4** of the **Working Remotely with Google Antigravity** series: *Inside the New Remote Agents Cloud Workbench*.

Attach this GitHub repository to a Remote Project in [Google Antigravity](https://antigravity.google.com) to try out the expanded Remote Agents workbench right away: launching a simple static site via the **Interactive Terminal**, opening **Live App Preview**, testing UI fixes with the **Built-in Cloud Browser Agent**, committing and pushing from **Git Review**, protecting tokens with **Network Secrets**, loading `AGENTS.md` and `.agents/skills`, uploading a personal skill, and running `/automation`, `/swarm`, and `agy --remote-agent`.

## Series Links
- **Part 1:** [Remote Control vs. Remote Agents & Your First "Hello World"](https://medium.com/google-cloud/working-remotely-with-google-antigravity-the-complete-3-part-guide-to-remote-control-remote-05a2703b245e)
- **Part 2:** [3 Practical Use Cases for Remote Control](https://medium.com/google-cloud/working-remotely-with-antigravity-part-2-3-practical-use-cases-for-remote-control-cdb92f8dc439)
- **Part 3:** [3 Practical Use Cases for Remote Agents](https://medium.com/google-cloud/working-remotely-with-antigravity-part-3-3-practical-use-cases-for-remote-agents-934352673c5c)
- **Part 4:** [Inside the New Remote Agents Cloud Workbench](https://medium.com/google-cloud/working-remotely-with-antigravity-part-4-inside-the-new-remote-agents-cloud-workbench-b14791782e88)

## Repository Layout

```text
.
├── .agents/
│   ├── environment.json                     # Example repo setup config (and /env-setup reference)
│   └── skills/
│       └── static-site-review/SKILL.md      # Repo skill loaded automatically in Remote Agents
├── AGENTS.md                                # Repo rules loaded automatically in Remote Agents
├── 01-static-site/
│   ├── index.html                           # Simple static workshop check-in page (starter draft)
│   ├── styles.css                           # Clean page styling
│   └── app.js                               # Button toggle script with 1 intentional element-ID bug
├── 02-secrets-and-env-check/
│   ├── check_outbound_config.py             # Verifies Network Secrets proxy injection vs. Environment Variables
│   └── test_outbound_config.py              # 3 unit tests with a local 127.0.0.1 mock echo server
├── 03-personal-skill-upload/
│   └── release-readiness-checklist/SKILL.md # Standalone 4 KB skill folder to upload in Customizations > Skills
└── assets/                                  # Editorial diagrams & verified static site preview screenshot
```

## Prerequisites
- **Zero external packages required:** Demo 1 uses static HTML/CSS/JS served by Python's built-in `http.server`, and Demo 2 uses the Python 3 standard library only.
- **For Remote Agents:** A personal Google Account on **Google AI Pro** or **Google AI Ultra** at [antigravity.google.com](https://antigravity.google.com) (or Antigravity App / Antigravity CLI `agy` v1.4.12+).

## Quickstart

### 1. Try It in Antigravity Remote Agents
1. Fork this repository if you want to commit and push changes in the **Review** pane.
2. Open [antigravity.google.com](https://antigravity.google.com) (or the Antigravity Desktop App), click the project selector in the message box, choose **Remote > GitHub Repositories**, and pick your repository. *(Remote Agents clone attached repos under `<github-owner>/antigravity-remote-agents-workbench` inside the cloud workspace.)*
3. Send a first prompt asking the agent to start the static web server so Antigravity surfaces the clickable preview card right in chat:
   ```text
   Inside the attached `antigravity-remote-agents-workbench` repository folder, list the files in `01-static-site/` and start `python3 -m http.server 8080 --directory 01-static-site --bind 127.0.0.1` in the background (running from the repository root) so I can preview http://localhost:8080.
   ```
4. Click the **preview card** in the agent's reply to view the live page, open **Terminal** in the **Overview** panel (`cd <github-owner>/antigravity-remote-agents-workbench`) to inspect the container directly, ask the agent to fix the starter text and broken button and test with the **Cloud Browser**, then open **Review** to inspect diffs, stage, commit, and push.

### 2. Verify Locally (Optional)

```bash
# Demo 1: Serve the static page locally on http://127.0.0.1:8080
python3 -m http.server 8080 --directory 01-static-site --bind 127.0.0.1

# Demo 2: Verify Network Secrets vs. Environment Variables unit tests
python3 -m unittest discover -s 02-secrets-and-env-check -v
```

## Disclaimer
The static web server command binds strictly to `127.0.0.1` for local and cloud-sandbox preview testing. Do not expose `python3 -m http.server` directly to the public internet.
