---
paths:
  - "**/config*.py"
  - "**/settings*.py"
  - "**/.env.example"
  - "**/.env.sample"
  - "**/*flags*.py"
  - "**/constants.py"
---

# Configuration and settings
- **One typed settings object**, validated at startup. Fail fast and loudly on a missing or malformed
  required value — never fall back to a default that silently works in dev and breaks in prod.
- Adding a setting means three edits, not one: the typed field, the example env file, and the
  deployment manifest or secret store. Missing the example file is how the next person loses an hour.
- **Know your nesting convention and its failure mode.** Nested-delimiter schemes (e.g. `A__B`)
  silently ignore near-miss names. Grep for the variable you expect to be read, and confirm the value
  actually arrived rather than assuming.
- Secrets are never defaults, never committed, never in the example file as real values. Use obvious
  placeholders, and keep the example file's keys in sync with the real schema.
- Settings are **immutable after startup**. No runtime mutation of the config object — pass values
  explicitly instead, or you create order-dependent behaviour that cannot be tested.
- No environment branching inside business logic (`if env == "prod"`). Express the difference as a
  configured value so every environment runs the same code path.
- Feature flags get an owner and a removal date. A flag older than its feature is permanent
  complexity; delete the dead branch when it lands.
- Document units and bounds in the field, not in a comment elsewhere: seconds vs milliseconds,
  inclusive vs exclusive, min and max. Timeouts and limits are where unit confusion causes outages.
- Config is loaded once at the edge and injected. Never read env vars deep inside a function.
