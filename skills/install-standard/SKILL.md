---
name: install-standard
description: Install this standard's path-scoped rules and AGENTS.md into the current repository, or check them for drift.
disable-model-invocation: true
---

# Install the standard into this repo

The plugin already provides the **skills, subagents and output style** — those load automatically.
A Claude Code plugin cannot ship `.claude/rules/`, `AGENTS.md` or `CLAUDE.md`, so this step copies
those in, once per repository.

## Install

```bash
python "$CLAUDE_PLUGIN_ROOT/scripts/install_standard.py"
```

If `$CLAUDE_PLUGIN_ROOT` is not set in your shell, find the plugin with `claude plugin details
ai-standard` and use that path.

It writes:
- `.claude/rules/*.md` — 13 path-scoped rule sets (zero context cost until a matching file is opened)
- `AGENTS.md` and `CLAUDE.md` — **only if absent.** Both are protected; pass `--force` to replace.
- `.ai-standard.json` — a SHA-256 manifest so drift can be detected later

## Then do the one manual step

Open `AGENTS.md`, go to the **PER-PROJECT SLOT** at the bottom, and fill in this repo's stack,
commands, layering and traps. That block is the only part that differs per project — everything
above it is portable.

## Check for drift

```bash
python "$CLAUDE_PLUGIN_ROOT/scripts/install_standard.py" --check
```

Reports `MODIFIED` for a locally edited rule, `MISSING` for a deleted one, and `NEW` for a rule added
to the standard since you installed. Exit code 2 means differences were found — useful in CI.

A `MODIFIED` rule is not automatically wrong: a repo may legitimately diverge. The point is that the
divergence is **visible** rather than silent. If the change is good, contribute it upstream.

## After installing
Confirm it worked by opening a Python file and running `/context` — the rule should appear as loaded.
