# RecallOps — Incident intelligence that remembers

HackwithHyderabad 4.0 prototype. A memory-first incident response workspace that helps on-call engineers avoid rediscovering verified lessons.

## Problem
Teams often investigate recurring outages as if they were new. The knowledge is buried in past tickets and postmortems. RecallOps retains operator-verified incidents with symptoms, root causes, unsuccessful attempts, successful mitigation and outcomes. On a new incident, it retrieves related experiences and synthesizes a human-reviewed triage brief.

## Quick start (Windows)
1. Install Python 3.10+ from https://www.python.org/downloads/ if needed. Select "Add Python to PATH" when installing.
2. Sign up at https://ui.hindsight.vectorize.io/ and create a memory bank. Copy the exact bank ID (not just the display name) and create an API key from Connect or the API keys control.
3. Extract the ZIP. Open the RecallOps folder and double-click `start.bat`. Enter your key at the hidden prompt, then your bank ID. Your key stays in the local process, not in browser JavaScript. Never share it.
4. Open http://127.0.0.1:8765 if the browser doesn't open automatically. Select Test connection.
5. To run again without entering the key each time, copy `.env.example` to `.env`, set key and bank ID, and run `python app.py`. The actual .env is gitignored. Never upload it.
6. The app binds to localhost by default; this is a local demo, not a deployed multi-tenant service.

No Python packages to install. Linux/macOS: run `python3 setup_run.py`.

Press Enter at the key prompt for offline sample preview. Preview uses ephemeral keyword matches, **not Hindsight or an LLM**. It is only for checking the interface. A successful live Hindsight demo is required for the hackathon.

## Demo flow
- Start with a new empty bank. Analyze the prefilled incident before loading history. Observe lack of historical evidence (if bank is empty).
- Click Load 3 synthetic postmortems. Wait for the retain receipt; if recall is empty, wait briefly then retry, since memory processing may take time.
- Analyze the same incident. The left card is a fixed generic reference; the right uses Hindsight reflect and should consider the recalled evidence. The live answer varies and the current root cause is not assumed.
- Review the historical evidence panel. INC-104 is designed to be the most relevant case; INC-118 and INC-126 are different failure modes.
- Record a new verified postmortem. Restart the app with the same bank ID and rerun a related query to demonstrate persistent cloud memory.
- Show the Hindsight dashboard with the same bank if permitted. Do not show API keys.

## Architecture
Browser UI → local Python HTTP server → Hindsight API
- **Retain:** POST /v1/default/banks/{bank_id}/memories with postmortem items.
- **Recall:** POST /v1/default/banks/{bank_id}/memories/recall with current symptoms.
- **Reflect:** POST /v1/default/banks/{bank_id}/reflect with a constrained triage prompt and recall evidence. Hindsight Cloud supplies its reasoning model; no separate LLM key is required.
- Human verifies the eventual resolution and retains new experience, creating a feedback loop.
- Bank persists independently of browser state; relaunching with the same bank recalls previous history.
- Baseline is a static checklist, **not a separate stateless LLM**. It illustrates a generic workflow vs evidence-specific triage, not a controlled AI benchmark.

## Tests
Run `python -m unittest -v test_app.py`. Tests verify offline sample workflow and real request structure/auth/sequence against a mock server. They do **not** certify connectivity to a real account. Use Test connection and complete the live demo with your cloud bank before submission.

## Limitations
All included incidents are synthetic. The agent offers advisory hypotheses only; it cannot execute production commands or automatically resolve incidents. It has no authentication beyond localhost, and is not production-ready. Memory is limited by available evidence and the correctness of the human-entered postmortem. Actual live results, response latency and accuracy depend on the Hindsight instance and must be tested with your own key. Do not use real secrets or customer data. Avoid reseeding a populated bank to prevent duplicate historical records.

## Official references
- Hindsight: https://hindsight.vectorize.io/
- API docs: https://api.hindsight.vectorize.io/docs
- Hindsight GitHub: https://github.com/vectorize-io/hindsight

## Hackathon submission checklist
- [ ] Live Hindsight connection validated.
- [ ] Band AI Desktop installed and used as required by organizer.
- [ ] Code pushed to GitHub, excluding .env and secrets.
- [ ] Demo video recorded showing before/after and persistent memory.
- [ ] Article, social media post and video per official content guide, for each team member.
- [ ] Submit required links by deadline and prepare live demo.
