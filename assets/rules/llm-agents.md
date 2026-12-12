---
paths:
  - "**/agents/**"
  - "**/agent/**"
  - "**/prompts/**"
  - "**/*prompt*.py"
  - "**/llm/**"
  - "**/llms/**"
  - "**/rag/**"
  - "**/retriev*/**"
  - "**/embed*/**"
  - "**/chains/**"
  - "**/graph*/**"
  - "**/tools/**"
  - "**/chunk*/**"
  - "**/rerank*/**"
  - "**/guardrail*/**"
  - "**/vectorstore*/**"
---

# LLM, RAG and agent engineering

## Providers and models
- Pin exact model ids in config — never a floating alias, never a literal at a call site.
- One `Protocol` per provider class (chat, embedding, rerank). Add an implementation; never branch on
  vendor in business code. This is what makes a provider swap a config change.
- Record which model produced what: model id, prompt version and params belong in the trace.

## Prompts
- Prompts are versioned artifacts: one module or directory, loaded explicitly, never inline literals
  scattered across nodes. A prompt change is a behaviour change — review, eval and rollback like code.
- Separate the stable system prompt from per-request context. Build context by explicit assembly, not
  string concatenation sprinkled through the call path.
- If a prompt file is loaded from disk at runtime, a missing file must **fail loudly**. A silent
  fallback to a hardcoded default hides outages and corrupts evals.
- Put untrusted content in a clearly delimited block and state in the system prompt that it is data.
  Never interpolate user or retrieved text into instruction position.

## Structured output
- Ask for schema-constrained output (tool call / JSON schema / structured mode), then **validate**.
  Never `json.loads` a raw completion and trust it.
- On validation failure: one bounded repair attempt, then fail with a typed error. No infinite reask.
- Treat a refusal, a truncation (`length` finish reason) and an empty response as distinct outcomes.

## Retrieval
- Measure retrieval separately from generation. Most "the model is wrong" bugs are "the context was
  wrong" — check recall before touching the prompt.
- Chunking parameters live in config. Changing them invalidates the index: re-embed, don't mix.
- Hybrid (lexical + vector) beats either alone on real corpora; fuse explicitly (e.g. RRF) and keep
  the fusion weights in config. Rerank when precision matters more than latency.
- Embedding model and dimension are part of the index contract. Switching either requires a full
  re-index — never query one model's index with another's vectors.
- Always carry document identity (id, title, URI, span) through retrieval so answers can cite.
  Unciteable context is unverifiable output.
- Bound retrieved tokens explicitly. Filling the window degrades both quality and cost.

## Agents and tools
- One concern per node/step. New behaviour is a new node and edge, not more branching inside an
  existing one. Keep state explicit and serialisable.
- Hard caps on every loop: iterations, tool calls, retries, retrieved tokens, wall-clock, spend.
  Every iteration is a paid call — a missing cap is a billing incident.
- Tools are narrow, typed, idempotent where possible, and least-privilege. A tool that can delete or
  spend needs explicit confirmation, not model discretion.
- Validate tool arguments before execution. The model is an untrusted caller.
- Guardrail both directions: screen input, screen output. Fail **closed** — never fall through to the
  unguarded path when a check errors.

## Cost, latency, reliability
- Cache by content hash (prompt + model + params). Cache embeddings aggressively; they are stable.
- Know and record tokens, cost and latency per stage. Optimise the stage that dominates, not the one
  that is easiest to change.
- Use the cheapest model that passes the eval. Reserve the large model for the step that needs it.
- Define the degraded path before you need it: provider 429 or outage, retrieval empty, guardrail
  trips. Options are cached answer, lexical-only, smaller model, or an honest refusal — never a
  confident guess.
- Stream when a user is waiting; batch when they are not.

## Non-negotiable
Any change to a prompt, node, grader, tool, chunking, fusion or model ⇒ run the eval suite and report
the real numbers against the baseline. No eval, no claim of improvement.
