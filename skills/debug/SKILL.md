---
name: debug
description: Investigate and resolve a bug, exception, regression or unexpected behaviour.
disable-model-invocation: true
---

# Debug

1. **Establish the fact pattern** — exact error and traceback, expected vs actual, and whether it
   reproduces reliably. An intermittent bug and a deterministic one get different strategies.
2. **Reproduce first, preferably as a failing test.** Do not fix anything you cannot trigger. If it
   only happens in one environment, the difference between environments *is* the lead.
3. **Narrow before reading.** Bisect the path: which layer, which call, which input. Check what
   changed recently (diff, deploy, dependency bump, config, upstream provider) before reading code.
4. **Usual suspects, in order of frequency:**
   - config not loaded as expected — wrong name, wrong prefix, silently ignored, default applied
   - environment difference — container vs local host, path, timezone, locale, platform
   - a dependency constructed in the wrong place, or a stale cached/singleton instance
   - async: unawaited coroutine, blocking call on the loop, shared mutable state across requests
   - data assumption violated — empty, null, duplicate, unicode, oversized, out of order
   - silent fallback hiding the real failure (a default that masks a missing file, key or service)
5. **Root cause, stated plainly, before any edit.** Distinguish it from the symptom; if you cannot
   explain why the broken behaviour occurs, you have not found it. No speculative fixes.
6. **Fix** — smallest safe correction at the right layer, plus the regression test. Confirm the test
   fails before the fix.
7. **Report** — root cause, why it was missed, fix, commands run with real output, residual risk, and
   whether the same class of bug exists elsewhere.

Never claim a bug is fixed on reasoning alone. Show the result.
