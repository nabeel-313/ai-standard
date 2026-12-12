---
name: adr
description: Write an Architecture Decision Record for a non-obvious technical choice.
disable-model-invocation: true
---

# Architecture Decision Record

Capture *why*, so the next engineer — or you in six months — doesn't relitigate it. Short and
honest beats long and promotional.

Write to `docs/decisions/YYYY-MM-DD-<slug>.md` (or the repo's existing location — check first).

```markdown
# <Decision, stated as what was chosen>
Date: YYYY-MM-DD · Status: proposed | accepted | superseded by <link>

## Context
The forces in play: requirement, constraint, scale, deadline, existing system, team skill.
What made this a real decision rather than an obvious default. Include the numbers you had.

## Options considered
For each: what it is, why it was plausible, and the specific reason it lost. An option with no
genuine appeal was never an option — don't pad the list.

## Decision
What was chosen, and the single most important reason.

## Consequences
What this makes easy. What it makes hard or expensive. What it forecloses.
What we accept as the cost, and what would make us revisit this.

## Revisit when
The concrete trigger — a scale threshold, a cost ceiling, a dependency change, a date.
```

Rules:
- Ground it in evidence from the codebase or real measurements. Don't assert a benchmark you didn't run.
- Record the option you nearly chose and why you didn't — that's the part with the real information.
- State the downside of the decision explicitly. An ADR with no costs listed is marketing.
- Never rewrite history: supersede an ADR with a new one, don't edit the old one silently.
