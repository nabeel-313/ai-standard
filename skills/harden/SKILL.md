---
name: harden
description: Production readiness review before shipping a service or significant feature.
disable-model-invocation: true
---

# Production readiness

A gate, not a checklist to tick. Verify each item against the code and config — if you cannot point
at the evidence, the answer is "no", not "probably".

## Correctness and rollback
- Tests cover the unhappy paths, not only the happy one.
- Reversible: rollback command known and the migration has a tested down-path.
- Behind a flag if the blast radius is wide; gradual rollout planned.
- Backward compatible with the version it deploys alongside — old and new run together.

## Observability
- Health endpoint, and **readiness distinct from liveness**.
- Structured logs with a trace/request id propagated across services.
- Metrics for what users feel: latency p50/p95/p99, error rate, saturation, queue depth.
- For AI paths: tokens, cost, cache hit rate, and quality metric per stage.
- An alert on a **symptom** a user would notice — not on CPU. Who receives it, and what do they do?

## Limits and failure
- Timeout and bounded retry on every outbound call; jittered backoff.
- Rate limits and quotas per principal, not just globally.
- Every input bounded: page size, batch, upload, string length, loop iterations.
- Degraded path defined for each dependency (see `/failure-modes`).
- Resource requests and limits set; graceful shutdown on SIGTERM.

## Security
- No secret in code, image layer, log, or client bundle.
- Authorisation enforced server-side per resource and action.
- Untrusted input validated at the boundary; model output never granted authority.
- Dependencies pinned; images pinned by digest.

## Cost and scale
- Known cost per request and projected at 10x traffic.
- Known binding constraint and the throughput where it breaks — measured, not guessed.
- Load tested at the expected peak.

## Operability
- Runbook: common failures and their first response.
- A named owner.
- Config documented, including units and bounds.

## Output
A table: item · status (**pass / gap / not applicable**) · evidence you observed · risk if shipped
as-is. Then a go / no-go recommendation with the blocking items listed first. State clearly which
items you verified by running something and which you only read.
