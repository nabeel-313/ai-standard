---
paths:
  - "**/*.tsx"
  - "**/*.jsx"
  - "**/*.vue"
  - "**/*.svelte"
  - "**/components/**"
  - "**/frontend/**"
  - "**/ui/**"
  - "**/app/**/page.tsx"
  - "**/pages/**"
  - "**/static/**"
  - "**/*.css"
  - "**/*.scss"
---

# Frontend

## Security — the client is public and hostile
- **No secret ever reaches the browser.** Anything in the bundle, in `NEXT_PUBLIC_*`, or in a network
  tab is published. Never call an LLM or paid provider directly from the client — proxy it through
  your backend so the key, the rate limit and the spend cap stay server-side.
- **Never render untrusted content as HTML.** `dangerouslySetInnerHTML`, `v-html` and
  `innerHTML` on model output, retrieved documents or user text is a live XSS hole — an LLM will
  happily emit a `<script>` or `javascript:` link because a retrieved document asked it to.
  Render as text, or sanitise markdown with an allowlist.
- Every validation in the UI is for UX only. Re-enforce it server-side; the client can be bypassed.
- Authorisation decisions are never made in the browser. Hiding a button is not access control.

## State and data
- Separate **server state** from **client state**. Fetch server data through one data layer
  (TanStack Query / SWR / RTK Query) and let it own caching, retries and invalidation. Don't copy
  fetched data into local state and hand-maintain it.
- Derive instead of duplicating. If a value can be computed from props or existing state, compute it —
  a second source of truth will drift.
- Effects synchronise with the outside world; they are not for deriving values or chaining state
  updates. Always clean up subscriptions, timers, observers and in-flight requests.
- List keys are stable ids from the data. Never the array index.

## Every async surface has four states
Render **loading, empty, error, success** explicitly — plus **streaming** and **aborted** for AI
output. The empty and error states are the ones that get skipped and the ones users actually hit.
- Streaming: render incrementally, keep the view scrolled sensibly, and give a working **Stop**
  button wired to an `AbortController`. Handle a stream that dies mid-response.
- Show which model or source produced the answer, and cite retrieved sources with links. An AI UI
  that cannot be verified by the reader is not finished.
- Make latency legible — skeletons or token streaming, not a spinner over a blank page.

## Contract with the backend
- Generate client types from the backend schema (OpenAPI / JSON Schema) rather than hand-writing a
  second copy. Two hand-maintained type definitions guarantee drift.
- Handle the API's real failure modes: 4xx with a useful message, 5xx with a retry, timeout,
  rate limit, and partial success. Never show a raw error payload or stack trace to a user.

## Accessibility and quality
- Semantic HTML first — `button`, `nav`, `label`, `main`. Reach for ARIA only when semantics can't
  express it. A `div` with an onClick is not a button.
- Keyboard reachable with a visible focus ring; label every input; never signal state by colour alone.
  Respect `prefers-reduced-motion`.
- Use the project's existing components and design tokens. Don't introduce a second button variant,
  a hardcoded hex, or a new UI library because it was faster.
- Measure before optimising. Add `memo`/`useMemo` to a proven re-render problem, not on principle.
  Lazy-load heavy routes and large dependencies; bundle size is a latency budget.
