---
name: review
description: Review the current changes for bugs, security risks, regressions and maintainability.
disable-model-invocation: true
---

# Review

Read the full diff first (`git status`, `git diff`; `--stat` first if large). Understand the intent
before judging the implementation.

Priority order — stop reporting style once you find something in the top three:
1. **Secrets and data** — credentials, tokens, connection strings, PII in logs, traces or fixtures.
2. **Security** — missing server-side authorisation, unvalidated input, unbounded limit, injection
   (SQL/shell/prompt), SSRF, fail-open guardrail, model output granted authority.
3. **Correctness** — the unhappy paths: empty, null, concurrent, duplicate, timeout, partial failure.
   Blocking I/O on an event loop. Import-time side effects. Off-by-one and boundary conditions.
4. **Contract and compatibility** — response schema, API shape, DB migration, prompt behaviour,
   event payload. Is this breaking for an existing caller? Is the migration reversible?
5. **Architecture** — logic in the wrong layer, data access outside its layer, dependency built
   inline, duplicated logic that already exists elsewhere, abstraction with one caller.
6. **AI-specific** — hardcoded model id or tuning constant, unbounded loop or retry, prompt change
   without an eval, retrieval change without re-indexing, cost or latency regression.
7. **Tests** — new behaviour uncovered, network in a unit test, non-deterministic test, assertion
   that would pass even when broken.
8. **Scope and hygiene** — unrelated files, generated artifacts, formatting churn, leftover debug code.

For each finding: severity (Critical/High/Medium/Low), `file:line`, what breaks, why it matters, the
fix. Report only what you can point at in the code; mark anything unconfirmed as "worth checking"
rather than a defect. Note what is genuinely good — a review that only criticises is not calibrated.
If it's clean, say so plainly. Don't change code unless asked.
