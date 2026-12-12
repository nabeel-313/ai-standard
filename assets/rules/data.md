---
paths:
  - "**/migrations/**"
  - "**/alembic/**"
  - "**/*.sql"
  - "**/models/**"
  - "**/repositories/**"
  - "**/schema*.py"
  - "**/database*.py"
  - "**/db/**"
---

# Data, schema and migrations
- **Every migration needs a tested down-path.** If it cannot be reversed, say so explicitly and
  describe the recovery plan before it runs. "We'll restore from backup" is a plan only if restore
  has been tested.
- **Expand, then contract.** Add a nullable column or new table, backfill, switch readers, switch
  writers, and only then drop the old shape. Never rename or drop in the same release that changes
  the code reading it — old and new code run simultaneously during a deploy.
- Backfills are batched, resumable and throttled. A single `UPDATE` over a large table takes locks
  and blocks production.
- **Parameterised queries only.** Never build SQL by string concatenation or f-string, whatever the
  source of the value.
- Know what the ORM emits. Check for N+1 on every relationship access in a loop — use eager loading
  explicitly rather than hoping. Look at the generated SQL before assuming a query is cheap.
- Index what you filter, join and sort on; confirm with a query plan rather than intuition. An index
  that is never used still costs every write.
- Transactions wrap a unit of work, not a whole request. Keep them short, never hold one across an
  external API call, and decide deliberately on the isolation level.
- Make writes **idempotent** where a retry is possible: natural keys, unique constraints, or upserts.
  A retried webhook or task must not duplicate rows.
- Let the database enforce invariants it can: NOT NULL, unique, foreign keys, check constraints.
  Application-only validation drifts.
- Store timestamps as timezone-aware UTC. Store money as integer minor units or `Decimal`, never float.
- Never log full rows or query results containing user data.
