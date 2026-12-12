---
name: cost
description: Analyse and reduce the cost and latency of an LLM or retrieval path.
disable-model-invocation: true
---

# Cost and latency review

Owning $/request and p95 is what distinguishes an engineer who ships a demo from one who runs a
system. Measure before changing anything — intuition about where time and money go is usually wrong.

## 1. Instrument and attribute
Break the request into stages (embed → retrieve → rerank → grade → generate → guardrail) and get,
per stage: calls per request, input and output tokens, latency p50/p95, and cost. If the trace data
isn't there, adding it is the first deliverable.

## 2. Find what dominates
- Which stage holds the most wall-clock? Which holds the most money? They are often different.
- Is cost driven by input tokens (context too large), output tokens (answers too long), or call
  count (loops, retries, per-chunk calls)?
- Look for N+1 model calls — a per-document grade or summarise step is the classic one.

## 3. The levers, cheapest first
- **Cache.** By content hash of prompt + model + params. Embeddings are stable — cache them hard.
  Report hit rate; an unmeasured cache is an assumption.
- **Shrink context.** Retrieve fewer, better chunks and rerank, rather than padding the window.
  Most context past the top few documents costs money and lowers quality.
- **Right-size the model per step.** Classification, grading, routing and extraction rarely need the
  frontier model. Reserve it for the step the eval proves needs it.
- **Cut calls.** Batch, parallelise independent stages, tighten loop and retry caps, short-circuit
  the obvious cases before the expensive path.
- **Cap output.** `max_tokens` and a prompt that asks for brevity.
- **Parallelise** what is independent; stream so perceived latency drops even when total doesn't.

## 4. Prove it didn't break quality
Every reduction is a trade until the eval says otherwise. Run the eval suite and report quality
alongside the saving. A 40% cost cut that loses 10 points of groundedness is a regression.

## Report
Per stage, before → after: latency p50/p95, tokens, $/request, plus the quality metrics. State the
new binding constraint, what you chose not to do and why, and the projected cost at 10x traffic.
