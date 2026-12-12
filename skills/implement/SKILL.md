---
name: implement
description: Implement a feature, enhancement or ticket.
disable-model-invocation: true
---

# Implement

1. **Clarify** — restate the requirement and its acceptance criteria in one line. Name what is
   explicitly out of scope. Ask only about what would change the design if wrong.
2. **Locate** — find the layer that owns the change and the nearest existing implementation of the
   same kind. Copy its shape. Note what already exists that you should reuse rather than rebuild.
3. **Plan** (anything non-trivial) — layers touched, new config keys, new dependency wiring, data or
   contract changes, tests to add, cost/latency impact, rollback. Wait for approval on schema,
   API-contract, prompt-contract or cross-service changes.
4. **Build** — smallest correct change. Config over literals. Inject dependencies. Handle the unhappy
   path as you go, not later. No drive-by refactors.
5. **Test** — the mirrored test for the new behaviour, plus the unhappy paths. If LLM behaviour
   changed, extend the eval set rather than only the unit tests.
6. **Validate** — run the targeted tests, then lint/format/type checks. Re-read your own diff and
   remove anything you didn't intend to change.
7. **Report** — files changed, commands run with real output, what is unverified, residual risk.

Never commit unless asked. Never run suites that hit live or paid services unprompted.
