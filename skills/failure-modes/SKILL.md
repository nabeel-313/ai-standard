---
name: failure-modes
description: Analyse how a system degrades when its dependencies fail, and specify the fallbacks.
disable-model-invocation: true
---

# Failure mode analysis

"How does this degrade?" is the question that separates a demo from a system. Inspect the real code
paths — find the actual timeouts, retries and error handlers rather than assuming they exist.

## 1. Inventory the dependencies
Every external call: database, cache, vector store, search, LLM provider, embedding provider, queue,
object store, third-party API, auth provider, your own downstream services.

## 2. For each, work through five states
Not just "down" — the partial states cause the worst outages.

| State | Ask |
|---|---|
| **Slow** | Does a timeout exist? Is it shorter than the caller's? Do requests queue until the pool is exhausted? |
| **Rate-limited** | Is 429 distinguished from a 5xx? Is backoff jittered? Does retrying make it worse? |
| **Erroring** | Retried how many times, and is the operation idempotent if it is? |
| **Wrong** | Garbage, empty, truncated, or stale-but-valid output. Is it validated, or trusted? |
| **Down** | Fail closed or fail soft? Is that the right choice for this path? |

**Cascade check:** does one dependency's failure exhaust a shared resource — connection pool, thread
pool, event loop, retry budget — and take down paths that don't use it?

## 3. Decide each path deliberately
- **Fail closed** — auth, authorisation, guardrails, payments, anything safety-relevant.
- **Fail soft** — enrichment, ranking, recommendations, non-essential context. Log every time it fires.
- **Degraded mode** — name it concretely: cached answer, lexical-only retrieval, smaller model,
  read-only, or an honest refusal. A confident guess is the one unacceptable option.

## 4. Verify, don't assume
Prove the behaviour with a test that injects the failure — kill the dependency, stub a timeout, force
a 429. An untested fallback is an assumption, and usually a wrong one.

## 5. Output
A table per dependency: failure state · detection · current behaviour · desired behaviour · blast
radius · user-visible effect · gap. Then the prioritised gap list, and what you actually tested
versus what you reasoned about.
