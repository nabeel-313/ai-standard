---
paths:
  - "**/Dockerfile*"
  - "**/compose*.y*ml"
  - "**/docker-compose*.y*ml"
  - "**/*.tf"
  - "**/deployment/**"
  - "**/k8s/**"
  - "**/kubernetes/**"
  - "**/helm/**"
  - "**/.github/workflows/**"
  - "**/Makefile"
---

# Infrastructure, containers and CI/CD
- **Pin everything.** Base images by digest or exact tag, actions by SHA, dependencies by lockfile.
  `:latest` anywhere in a deploy path is an unreproducible build.
- **Images:** multi-stage, non-root user, minimal base, no build tools in the runtime layer. Secrets
  are never `COPY`'d, `ARG`'d or `ENV`'d — layers are permanent and readable.
- Order layers by change frequency: dependencies before source, so a code edit doesn't reinstall the world.
- **Deployments** declare resource requests and limits, a readiness probe distinct from liveness, and
  a graceful shutdown path (handle SIGTERM, drain, respect `terminationGracePeriod`).
- Secrets come from a secret store or CI secret, referenced by name. Never plaintext in a manifest,
  values file, workflow or committed `.env`.
- **CI:** fast deterministic checks on every PR; no live external services in the default test job.
  Fail the build on a real failure — a step with `continue-on-error` is documentation, not a gate.
- Least-privilege credentials in CI: scoped, short-lived, OIDC over long-lived keys. A deploy key that
  can also delete is a liability.
- **Deploys are explicit and reversible.** Know the rollback command before shipping. Guard the
  production trigger — a push to the wrong branch must not reach prod by accident.
- Infra changes are planned before applied (`terraform plan`, `--dry-run`, `kubectl diff`) and are
  idempotent. Never mutate live state by hand and leave code behind.
- Every service exposes health, metrics and structured logs with a trace id from day one. Instrument
  before you need it; alert on symptoms users feel, not on CPU.
