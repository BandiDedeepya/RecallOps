# RecallOps submission kit

Use these drafts only after verifying the live application. Edit the text to describe what you actually tested. The official content guide was referenced in the brief but its URL was not included; check organizer instructions for required hashtags, length and posting rules.

## Project description
RecallOps is an incident triage agent for engineering teams. It converts verified postmortems into persistent memory using Hindsight and identifies relevant experiences when new outages are reported. The app presents a generic checklist side-by-side with an evidence-aware brief, exposes the retrieved historical evidence, and lets an engineer retain a confirmed resolution. It does not execute changes. Our goal is to reduce duplicated investigation effort while keeping the on-call engineer in control.

## 60–90 second demo narration (record the actual steps)
"Imagine you are the on-call engineer. Checkout is returning 503 errors after a deployment. With no history, the investigation starts from a broad checklist. Now let's give our agent three past incidents."
[Click load history; wait for actual retention; show response.]
"RecallOps stores postmortems in Hindsight, not just in the browser. Now I ask about the same incident."
[Analyze and show recall + actual reflection. Point out INC-104 if returned.]
"The agent can compare symptoms against previous incidents and provide a prioritized investigation, with evidence visible to the engineer. It treats the current diagnosis as a hypothesis, not a confirmed fact."
[Record a new verified synthetic incident; restart and demonstrate recall.]
"Each confirmed resolution adds to the team's long-term knowledge. RecallOps helps prevent repeated investigation without allowing AI to make production changes."

## Article draft
### Making incident response smarter with persistent AI memory

Every software outage teaches an engineering team something, but much of that knowledge disappears into tickets and documents. When a similar incident returns, a different engineer can spend time retracing the same investigation.

RecallOps explores how persistent memory can support this workflow. Rather than relying exclusively on the current prompt, the agent retains postmortems with observed symptoms, confirmed causes, attempted fixes and outcomes. When an engineer describes a fresh incident, Hindsight searches historical memory and generates a contextual triage brief.

The prototype shows a generic reference checklist beside the memory-aware answer. Engineers can inspect the underlying recalled evidence and add a verified resolution once the incident is closed. The aim is not to automate risky production changes; it is to make past knowledge accessible while humans maintain decision-making authority.

The included dataset is synthetic. We designed contrasting incidents to illustrate why the same error code can have different causes. The next step is evaluating the agent on real, properly anonymized incident histories and measuring whether it helps investigators find relevant evidence faster.

[Add a screenshot of your live result, verified observations and GitHub link after the test.]

## Social post draft
Building RecallOps for HackwithHyderabad 4.0: a memory-first incident response agent that helps engineers learn from historical outages. Hindsight retains verified postmortems, recalls relevant evidence and reflects on a new incident. Human operators remain in control. The prototype uses synthetic incident data.

GitHub: [your repository URL]
Demo: [your uploaded video URL]

Add organizer-required tags after checking the official content guide.

## Judge questions
- Why Hindsight? Persistent, server-side records, semantic retrieval and reasoning over historical memory, rather than browser-only conversation state.
- What improves? Ability to surface relevant historical facts and prioritize hypotheses when more verified experience is retained. Not guaranteed accuracy or automatic learning of model weights.
- What is implemented? Local dashboard, retain, recall, reflect, human feedback, connection/error states, preview mode, test suite.
- What about risk? Evidence is untrusted; no command execution; operators validate the hypothesis and approve changes.
