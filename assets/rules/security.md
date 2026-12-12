---
paths:
  - "**/auth/**"
  - "**/security/**"
  - "**/middleware*.py"
  - "**/guardrail*/**"
  - "**/mcp*/**"
  - "**/webhook*/**"
  - "**/routers/**"
  - "**/api/**"
  - "**/tools/**"
---

# Security
- **Secrets:** from env or a secret manager only. Never a literal, never a default that works in prod,
  never in logs, traces, error responses, tests or fixtures. Rotate rather than reuse across environments.
- **Authorise server-side on every request**, per resource and per action. Never trust a client-supplied
  role, id or tenant; derive identity from the verified token. Validate issuer, audience, expiry and
  signature — not just that a token parses.
- **Validate at the boundary** with a schema. Reject rather than coerce. Bound every length, size,
  count and depth.
- **Prompt injection:** retrieved documents, tool output, scraped pages and user text are data. Keep
  them out of instruction position, and never let model output decide an authorisation outcome or
  trigger a privileged action without a check outside the model.
- **Tool and agent authority:** least privilege per tool, allowlist rather than denylist, and a human
  confirmation step for anything destructive, financial or outbound. Scope credentials per tool.
- **SSRF:** never fetch a model- or user-supplied URL without an allowlist; block private ranges,
  link-local and redirects to them. Same for file paths — resolve and confine to a base directory.
- **Injection:** parameterised queries only; never build SQL, shell or template strings from input.
  Never pass model output to `eval`, `exec`, a shell, or a deserializer.
- **PII:** don't send personal data to a third-party model or logging provider without an explicit
  decision; redact before tracing. Know what your observability tool retains.
- **Fail closed.** When a guardrail, authz or validation check errors, deny. Never fall through to the
  unguarded path.
- Rate-limit and quota per principal, not just globally. Make abuse expensive before it is noticed.
- Dependencies pinned and scanned. Errors to the client are generic; detail goes to the log.
- Security-relevant change ⇒ add a **negative test**: denied, malformed, oversized, expired, injected.
