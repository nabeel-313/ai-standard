---
paths:
  - "**/eval/**"
  - "**/evals/**"
  - "**/evaluation/**"
  - "**/benchmark*/**"
  - "**/*golden*"
  - "**/*eval*.py"
  - "**/datasets/**"
---

# Evals — how quality gets proven

## Dataset
- Fixed, versioned and committed. An eval set that drifts cannot show regression.
- Derived from real failures and real traffic, not invented happy paths. Every production bug earns a case.
- Hold out a slice you never iterate against, or you are fitting the prompt to the test.
- Record per case: input, expected behaviour (or reference), and the capability it covers. Keep a
  failure taxonomy so results are actionable, not a single number.

## Metrics — measure the stages separately
- **Retrieval:** recall@k, precision@k, MRR or nDCG against known-relevant documents. A generation
  metric cannot tell you retrieval broke.
- **Generation:** groundedness/faithfulness (is every claim supported by context?), answer relevance,
  completeness, and refusal correctness on out-of-scope input.
- **Operational:** p50/p95 latency, tokens and cost per request — report them alongside quality.
  A quality win that triples cost is a trade-off, not a win.
- Pick the metric before running, not after seeing results.

## LLM-as-judge
- Pin the judge model and the rubric; version both. A judge that changes invalidates history.
- Never judge with the model under test, and never let the judge see which variant it is scoring.
- Calibrate against human labels on a sample once, and re-check periodically. An uncalibrated judge
  measures its own preferences.
- Score narrow, concrete dimensions with explicit criteria. "Is this good, 1–10" is noise.

## Running and reading
- A mocked LLM tests plumbing, not quality. Keep those as unit tests — but do not call them an eval.
- Non-determinism is real: temperature 0 and fixed seeds where available, and report n and variance.
  Never celebrate a move inside the noise band — know your noise band first.
- Record a baseline. Every run compares against it, and the number goes in the PR description.
- Set an explicit regression threshold and fail on it. A gate that never fails is decoration.
- Cheap deterministic checks gate the PR; full judge-based suites run nightly or pre-release, because
  they cost real money.
- Track results over time in the experiment/observability tool, not in a terminal scrollback.
