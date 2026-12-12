---
name: design
description: Write a system design document for a new service, subsystem or significant change.
disable-model-invocation: true
---

# Design document

Write this **before** the code. The goal is for a reviewer to find the flaw on paper, where it is
cheap. Explore the current system first — design against what exists, not against an idea of it.

Write to `docs/design/<slug>.md` (or the repo's existing location).

```markdown
# <Name>
Author · Date · Status: draft | in review | approved

## Problem
What is broken or missing, for whom, and the cost of leaving it. Lead with evidence, not solution.

## Goals / Non-goals
Goals are testable. Non-goals are the scope discipline — name what you are deliberately not solving.

## Constraints
Latency and cost budget, scale (QPS, data volume, growth), compliance, team size, deadline,
what you cannot change.

## Proposed design
The shape: components, data flow, and where state lives. One diagram beats three paragraphs.
Then the interfaces — API shapes, schemas, events — because those are what others build against
and what is expensive to change later.

## Alternatives considered
Each with the reason it lost. Include "do nothing" and "buy instead of build".

## Failure modes
Per dependency: what happens when it is slow, rate-limited, returns garbage, or is down.
What degrades, what fails closed, what the user sees. Blast radius and recovery.

## Scale and cost
Where it breaks and which resource binds first. Cost per unit of work, and at 10x.

## Rollout and rollback
Migration, backfill, feature flag, shadow or A/B, success metric, and the rollback trigger.

## Open questions
The ones you want the reviewer to resolve. Be specific about what you need from whom.
```

Rules:
- Quantify. "Fast" and "scalable" are not design. Give numbers or say they are unknown and how
  you'll find out.
- The failure-modes and rollback sections are what separate a design from a sketch. Never skip them.
- Keep interfaces explicit and name what is a breaking change for an existing caller.
- Flag the riskiest assumption at the top so review attention goes there.
