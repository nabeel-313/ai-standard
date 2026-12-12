@AGENTS.md

# Claude Code

## Execution
- Simple task: locate the code, make the minimal change, run the targeted test.
- Non-trivial: explore, then propose a plan before editing. Don't widen scope mid-task.
- Blocked or genuinely ambiguous? Do everything that doesn't depend on the answer, then ask one
  specific question. Don't stall, and don't guess on something expensive to undo.

## Delegation — keep main context cheap
- Any question needing a sweep of more than ~3 files: use the `explorer` agent. Its file reads stay
  out of this context; only the report returns.
- Before reporting work as ready: run the `reviewer` agent on the diff.
- Skills cost nothing until invoked, so reach for them. Invoke explicitly:
  - **Build** `/implement` `/debug` `/review`
  - **Prove** `/eval` `/cost` `/scale`
  - **Harden** `/threat-model` `/failure-modes` `/harden`
  - **Record** `/adr` `/design` `/status` `/onboard`
- `/clear` when switching task. Stale context costs more than re-reading.

## Verification
Prefer running the real thing over asserting it works. If a command fails, show the failure — a
red test result is information, not a setback to hide.

## Reporting
What changed · files touched · commands run with their real output · what is unverified · residual
risk. Never describe validation you didn't execute.
