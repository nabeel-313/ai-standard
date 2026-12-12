---
paths:
  - "**/tests/**"
  - "**/test_*.py"
  - "**/*_test.py"
  - "**/conftest.py"
---

# Tests
- **No network in a unit test, ever.** Mock at the boundary: LLM, embedding, vector store, DB, cache,
  queue, webhook. A unit test that needs the internet is a broken test.
- Mock the **seam you own** (your client interface), not the third-party library's internals —
  otherwise the test breaks on every SDK upgrade and proves nothing.
- **Determinism:** fixed seeds, temperature 0, frozen time, sorted iteration. No reliance on dict
  ordering, wall-clock, locale or network latency. A flaky test is worse than no test.
- Mirror the source tree so the test for a module is findable from its path.
- Test **behaviour and contract**, not implementation. Don't assert on log text, private attributes,
  or call counts unless the count is the contract.
- Cover the unhappy paths: empty, malformed, oversized, duplicate, unauthorised, timeout, provider
  error, partial failure. The happy path is the least interesting case.
- Every bug fix gets a regression test that fails before the fix and passes after. Verify it fails first.
- Mark slow or service-dependent tests so they can be deselected; the default suite must run offline
  and fast. Keep integration tests separate from unit tests.
- Use factories/builders for fixtures instead of hand-built dicts; keep fixtures minimal and local.
- Assertions carry a message or compare whole structures — a bare `assert x` tells you nothing on failure.
