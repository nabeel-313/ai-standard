---
name: eval
description: Build, extend or debug an evaluation suite for LLM, RAG or agent behaviour.
disable-model-invocation: true
---

# Eval

An eval exists to answer one question: **did this change make the system better or worse, and by
how much?** If it can't answer that, it isn't an eval.

## 1. Define the claim
Write the sentence you want to be able to say ("retrieval recall@5 improved from X to Y with no
groundedness regression"). The metric follows from the claim, not the other way round.

## 2. Check what exists
Read the current eval setup before adding to it. A common failure: a suite that mocks the model and
therefore measures plumbing. That is a useful unit test — but it cannot support a quality claim, and
should not be called an eval.

## 3. Dataset
- Fixed, versioned, committed. Sourced from real traffic and real failures.
- Cover deliberately: typical, hard, ambiguous, adversarial, out-of-scope (should refuse), and
  known-past-bugs. Label each case with the capability it tests.
- Keep a held-out slice you don't iterate against.
- Start small and honest — 30 well-chosen cases beat 500 generated ones.

## 4. Metrics, by stage
- **Retrieval:** recall@k, precision@k, MRR/nDCG against known-relevant ids. Measure this first.
- **Generation:** groundedness (every claim supported by context), answer relevance, completeness,
  correct refusal.
- **Operational:** latency p50/p95, tokens, cost per request — always reported alongside quality.
- If a judge model is used: pin it, version the rubric, never use the model under test, score narrow
  concrete dimensions, and calibrate against human labels on a sample.

## 5. Make the result trustworthy
- Establish and commit the **baseline** before changing anything.
- Measure the noise band: run the baseline n times and report variance. A change inside the noise is
  not a result.
- Fix seeds and temperature where the provider allows it.
- Set an explicit regression threshold that fails the run. A gate that cannot fail is decoration.

## 6. Wire it in
Cheap deterministic checks on every PR; full judge-based suite on a schedule or pre-release, because
it costs real money. Persist results over time so trends are visible, not just the latest run.

## Report
Metric by metric: baseline → new, with n and variance, plus cost and latency deltas. State plainly
whether the claim held. A negative result, clearly reported, is a successful eval.
