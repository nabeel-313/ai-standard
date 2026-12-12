---
name: threat-model
description: Threat model a feature or system, including AI-specific attack surface.
disable-model-invocation: true
---

# Threat model

Explore the real system first — model what is built, not what was intended.

## 1. Frame it
- **Assets:** what an attacker wants (data, credentials, compute, spend, reputation, model output).
- **Entry points:** every place untrusted input enters — endpoints, webhooks, uploads, queues,
  retrieved documents, tool results, model output, third-party callbacks.
- **Trust boundaries:** draw them. Most real vulnerabilities live where data crosses one and the
  check was on the wrong side.
- **Actors:** anonymous user, authenticated user, another tenant, insider, compromised dependency,
  the model itself.

## 2. Walk the classics
Per entry point: spoofing · tampering · repudiation · information disclosure · denial of service ·
elevation of privilege. For each, name the existing control, or state there is none.

## 3. AI-specific surface — do not skip
- **Prompt injection:** direct, and indirect through retrieved documents, scraped pages, file
  contents, tool output. What can injected text cause? If it can trigger a tool, spend money, or
  change an authorisation outcome, that is a privilege escalation path, not a content issue.
- **Tool authority:** what is the worst a model-chosen tool call can do? Enumerate destructive,
  financial and outbound-network tools, and what sits between the model and the action.
- **Data exfiltration:** can output smuggle data out — rendered image URLs, markdown links, an
  attacker-controlled endpoint, an error message?
- **Cross-tenant leakage** through retrieval, shared index, shared cache or shared conversation state.
- **Cost as a DoS vector:** unbounded loops, long contexts, recursive tool calls, expensive retrieval.
- **Output handling:** is model output ever rendered as HTML, parsed as code, passed to a shell,
  deserialised, or used in a query?
- **Supply chain:** MCP servers, plugins, model providers, embedding services — what do they see,
  and what do they return that you trust?

## 4. Rate and decide
Likelihood × impact. For each real risk: **mitigate, detect, accept, or transfer** — and say which,
with an owner. An unrated list is not a threat model.

## 5. Output
Write to `docs/security/threat-model-<scope>.md`: assets, boundaries diagram, findings table
(risk · vector · likelihood · impact · control · decision · owner), and the negative tests that now
prove each mitigation. Flag anything you could not inspect rather than assuming it is safe.
