---
name: onboard
description: Write the architecture and onboarding guide for a codebase, for an engineer joining it.
disable-model-invocation: true
---

# Onboarding guide

Written for a competent engineer who has never seen this repo. Success is them making a correct,
conventional change on day one without asking you.

Explore the real codebase first. Document what is there, including the parts you would change — a
guide that describes the intended architecture instead of the actual one is a trap.

## Structure

```markdown
# <Repo> — orientation

## What this does, and for whom
Two paragraphs. The problem, the users, where it sits among its neighbours.

## Run it locally
Exact commands, in order, from a fresh clone. What you need installed first, which
credentials are required and where to get them, and how to tell it is working.
The most common setup failure and its fix.

## The shape of the code
The directory map with one line each — only the directories that matter.
The layering rule and which direction dependencies flow.
Where a request enters and the path it takes to a response.

## Conventions that are not obvious
How dependencies are constructed and injected. Where configuration lives and how it
is named. The error-handling pattern. The testing pattern and how to run a subset.
Each one as "do X, not Y", because that is what a reviewer will tell them anyway.

## Making your first change
A worked example: add a trivial endpoint or equivalent. Every file to touch, in order,
and how to validate. This section earns the whole document.

## Traps
The things that have cost someone a day. Silent failures, environment differences,
platform quirks, anything that fails in a way that misdirects.

## Where to look next
The three files worth reading in full, and why. Who or what to ask.
```

## Rules
- Verify every command by running it. An onboarding doc with a broken command destroys trust in the
  rest of it on page one.
- Name the traps honestly, including ones that are embarrassing. That is the highest-value content.
- Link to the source of truth rather than restating it, so it degrades slowly.
- Say plainly where the architecture is inconsistent, and which pattern is the one to copy.
