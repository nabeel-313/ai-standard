---
name: status
description: Write an honest implementation status report that distinguishes authored from verified from operational.
disable-model-invocation: true
---

# Status report

The purpose is to be **trustworthy**, not reassuring. A status doc that overstates readiness is how
a team ships an outage. Its value comes entirely from the fact that nothing in it is inflated.

## The three states — the whole point
| State | Means | Promotion requires |
|---|---|---|
| **Authored** | The artifact exists and is internally consistent. Nothing has been executed. | — |
| **Verified** | Executed at least once and the result observed. | Quote the actual output. |
| **Operational** | Runs automatically in CI, or as a registered runtime/scheduled job. | Name where it runs. |

**Never promote a row without evidence.** "The file exists" is Authored, not Verified — no matter how
correct the code looks. "It worked on my machine" is Verified, not Operational.

## Method
1. **Inventory** what is claimed — components, scripts, endpoints, pipelines, gates.
2. **For each, find the evidence.** Run it if running it is cheap and safe. Read the CI config to tell
   Verified from Operational. Do not infer from the presence of a file.
3. **Record the blocker** for anything not at the state it should be. A blocker is specific: a
   missing credential, an unrun workflow, a pending human approval, an untested path.
4. **Date it** and name the host or environment the observations came from.

## Report
Write to `docs/implementation/STATUS.md` (or the repo's existing location):
- The state definitions, so a reader can calibrate.
- A table per area: component · state · evidence or blocker.
- What changed since the last update.
- An explicit list of **what is not true yet** — the section readers actually need.

## Discipline
- A failing gate reported as failing is a correct report, not a problem to smooth over.
- Pending human approval stays pending. Never record an approval on someone's behalf.
- If you could not verify something, write "not verified" rather than leaving it ambiguous.
