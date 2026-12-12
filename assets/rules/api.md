---
paths:
  - "**/routers/**"
  - "**/api/**"
  - "**/endpoints/**"
  - "**/handlers/**"
  - "**/main.py"
  - "**/app.py"
  - "**/dependencies.py"
  - "**/middleware*.py"
---

# HTTP / API layer
- **Thin handlers.** A handler validates via schema → calls one injected service → returns a schema.
  No DB queries, no business branching, no client construction, no broad `try/except`.
- **Layering:** transport → service (logic) → repository (data). Never skip or invert. Data access
  stays in the repository; a service takes a repository, not a session or engine.
- **Never leak internals.** Don't return ORM objects, raw dicts or exception text. Response models are
  explicit, and error responses never carry stack traces, SQL or provider messages.
- **Dependencies** are built once in the app lifespan and injected. Nothing constructed per request
  that could be shared; nothing shared that holds per-request state.
- **Bound every input:** page size, limit, batch length, upload size, string length, query depth. An
  unbounded `limit` is a denial-of-service.
- **Timeouts and retries** on every upstream call, with a circuit breaker or fallback for the ones
  that fail often. Propagate a request/trace id.
- Correct status codes; `4xx` for caller error, `5xx` only for genuine server fault. Mutating endpoints
  that can be retried need an idempotency key.
- Separate **liveness** (process up) from **readiness** (dependencies reachable). Never gate liveness
  on an external service.
- Streaming (SSE/websocket): send headers early, flush incrementally, handle client disconnect, and
  cap total duration and token count.
- Long work goes to a queue or background worker, not an in-request `await` the client waits on.
