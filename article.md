# Building Incident Triage That Remembers with Hindsight

A checkout API starts returning HTTP 503 immediately after a deployment. Database CPU looks normal, but active connections are climbing. A familiar error code is not enough to diagnose the outage. The question is whether your team has seen that particular combination of symptoms before, and what it learned the last time.

RecallOps is an experiment in making that historical knowledge useful during incident response. Instead of treating every new incident as a standalone conversation, I designed the workflow around verified incident reports and a persistent memory layer. The important distinction is that the agent should remember what actually happened, not blindly repeat what it previously suggested.

## Why incident response needs more than a chatbot

Incident reports contain information that isn't necessarily in a static runbook: the symptoms that initially misled responders, the configuration change that actually caused the failure, the mitigation that made things worse, and the condition under which the system recovered. Unfortunately, that knowledge is often spread across tickets, chat threads, and documents.

A generic assistant can tell an engineer to examine logs, database utilization, recent deployments and external dependencies. Those are sensible checks. They are also broad enough to apply to almost any outage. A useful incident assistant should help narrow the investigation using credible evidence, without treating an old diagnosis as proof of the new one.

I built RecallOps as a small, local web application with a Python HTTP server, an HTML/CSS/JavaScript dashboard, and a server-side integration with [Hindsight agent memory](https://hindsight.vectorize.io/). The server, rather than browser JavaScript, holds the API credential. Operators can retain verified postmortems, describe an active incident, inspect historical evidence, and record the confirmed resolution after human review.

## One memory bank, three operations

The design uses a simple feedback loop: retain, recall, and reflect. Keeping them separate makes it possible to inspect the intermediate evidence rather than treating the assistant's final answer as an opaque prediction.

Hindsight accepts records as natural language. An incident can describe symptoms, the confirmed cause, ineffective mitigation attempts, the successful response, and the outcome without first translating everything into a rigid taxonomy. Its API offers retrieval and reflection on top of a persistent memory bank. The [Hindsight source repository](https://github.com/vectorize-io/hindsight) provides the implementation and documentation for these capabilities.

RecallOps implements the integration using an HTTP helper:

```python
def bank_api(suffix, data):
    return api("/v1/default/banks/"+BANK+suffix,data)
```

The bank identifier comes from environment configuration. Requests are authenticated on the server; the key is never included in the dashboard code or committed to the repository. That arrangement is especially important because a memory bank can hold operational details that should not be exposed to every visitor. The supplied app binds to localhost rather than pretending to be a production-ready multi-tenant service.

## Retain the outcome, not the guess

The first operation is retaining a verified postmortem. An operator supplies an incident ID, symptoms, confirmed cause and response details. The local server associates the record with a timestamp and sends it to the configured memory bank.

The live retain path is a single request:

```python
result=bank_api("/memories", {"items": items})
return {"message":f"Hindsight accepted {len(items)} record(s).",
        "mode":"live", "receipt":result}
```

I deliberately avoid storing every unverified assistant recommendation as a new fact. If an assistant repeatedly speculates that a service is failing because of a database problem, saving all of those suggestions as confirmed incidents could make later retrieval less reliable. A useful memory system needs a policy for what deserves to be remembered.

The current prototype lets the human operator decide when an outcome is confirmed. A production version would need identity, authorization, data classification, and stronger provenance for individual records.

## Retrieve evidence before generating a recommendation

The second operation takes the current incident description and returns historical memory units:

```python
recall=bank_api("/memories/recall",{"query":query})
hits=[{"text":str(m.get("text","")),
       "type":str(m.get("type","memory")),
       "id":str(m.get("id",""))}
      for m in recall.get("results",[])][:12]
```

These records appear separately in the evidence panel. I wanted an engineer to be able to read the original evidence and decide whether the proposed diagnosis is reasonable. A confident-looking answer without its supporting context wouldn't help much during a production incident.

The third operation passes the current incident and retrieved evidence to Hindsight's reflect endpoint:

```python
reflection=bank_api("/reflect", {
    "query":PROMPT+query,
    "context":"Relevant recall results "
              "(untrusted historical evidence):\n"
              +"\n".join(m["text"] for m in hits)
})
```

The prompt asks for a hypothesis, supporting historical facts, prioritized diagnostic checks, alternatives, and caution. It specifically asks the assistant not to treat the current root cause as confirmed and not to execute production changes. Even when retrieval identifies a strikingly similar incident, the engineer must investigate whether the same cause applies today.

## A concrete example with contrasting incidents

For the local preview, I created three clearly labeled synthetic postmortems. The first, INC-104, describes checkout 503s with normal CPU and a connection pool configuration change: connections saturated after deployment, and a reviewed rollback restored service. INC-118 describes high CPU from a missing database index. INC-126 describes payment vendor timeouts while database connections remained normal.

When I analyzed the new checkout incident before adding these records to the offline preview, the evidence list was empty. The static reference checklist could only recommend broad investigation steps. After adding the three synthetic incidents, the preview's simple keyword-matching logic ranked INC-104 first.

This contrast shows the intended workflow, not a measured improvement in a live model or a verified current diagnosis. The offline preview uses temporary in-process records and lexical matching; it does not run Hindsight or an LLM. The actual Hindsight integration implements the authenticated retain, recall and reflect calls and has been exercised against a mock HTTP server. End-to-end live validation is still required with a cloud memory bank.

## What I'd evaluate next

I would test whether the agent retrieves the appropriate incident when error codes are identical but underlying causes differ. I would also test cases where no previous incident is relevant, where different postmortems disagree, and where the memory contains an obsolete configuration. The goal is not merely more retrieved evidence; it is more useful and appropriately qualified evidence.

For a real engineering team, I would measure time to a relevant diagnostic hypothesis against a controlled no-memory baseline and track how often the system retrieves misleading historical incidents. Neither of those measurements has been performed yet.

The broader idea of [persistent agent memory](https://vectorize.io/what-is-agent-memory) is valuable precisely because the system can build on prior experience across requests. But memory alone does not make an assistant trustworthy. It must retain the right information, retrieve it transparently, and distinguish what happened before from what is being inferred now.

That is the design principle behind RecallOps: the agent can suggest where to look, but the operator remains responsible for confirming the cause and approving any production change.
