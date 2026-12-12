---
name: scale
description: Capacity analysis — find the binding constraint and what breaks at 10x.
disable-model-invocation: true
---

# Scale analysis

Answer two questions with numbers: **what binds first**, and **what breaks at 10x**. "It should
scale" is not an answer.

## 1. Establish today's numbers
Current traffic (RPS, peak:average ratio), data volume and growth rate, and the per-request cost in
latency, tokens, money and queries. If these aren't measured, measuring them is the deliverable —
don't model on guesses.

## 2. Find the binding constraint
Walk the request path and, for each resource, state the ceiling and the current headroom:
- **Connection pools** — the classic first limit. Pool size × workers vs the database's max.
- **Thread/worker/event-loop capacity**, and anything blocking on it.
- **Third-party quotas** — LLM tokens-per-minute, embedding rate limits, API quotas. Usually the real
  ceiling in an AI system, and the one people forget.
- **Vector/search index** — shard size, memory, recall degradation as the corpus grows.
- **Database** — IOPS, lock contention, table scans that were fine at 10k rows.
- **Memory and cold starts** under concurrency, not at idle.
- **Cost** — the budget is a scaling limit as real as CPU.

The binding constraint is the lowest ceiling, not the most obvious component.

## 3. Project
At 10x, which ceiling is hit first, and at what multiple? What is the second? Distinguish what scales
**linearly** (stateless workers), what scales **worse than linearly** (anything doing N+1, cross-shard
fan-out, or per-item LLM calls), and what does not scale at all (a single writer, a global lock, an
in-process cache, a per-request full-table read).

## 4. Separate the limits
Be explicit about whether a measured ceiling is the **system's** or the **load generator's** — a
single-machine load test routinely measures its own limit and reports it as the service's.

## 5. Options, with costs
For each constraint: the cheap mitigation (cache, batch, index, pool tuning, right-size the model),
the structural fix (shard, queue, read replica, async the slow path), and what each costs in money and
complexity. Say which you would do now and which can wait, with the trigger that makes it urgent.

## Output
A table: resource · current load · ceiling · headroom · multiple at which it binds · mitigation.
Then the projected cost per request at 10x, the first three things that break in order, and which
numbers you measured versus estimated.
