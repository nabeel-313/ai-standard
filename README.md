# AI Engineering Standard

A portable engineering standard for production AI systems, packaged as a Claude Code plugin.
Python-first: LLM / RAG / agentic services, FastAPI backends, ML pipelines, their deployment path,
and the frontend in front of them.

Designed so that **comprehensive guidance costs almost nothing in context**. About 15,000 tokens of
standards are available; roughly 1,750 are loaded on a normal turn.

## Install

```
/plugin marketplace add nabeel-313/ai-standard
/plugin install ai-standard@nabeel-standards
```

That gives you the skills, subagents and output style immediately. Then, **once per repository**:

```
/install-standard
```

which copies the path-scoped rules and `AGENTS.md` in — a plugin cannot ship those (see
[Why two steps](#why-two-steps)).

Shell equivalents:

```bash
claude plugin marketplace add nabeel-313/ai-standard
claude plugin install ai-standard@nabeel-standards
python "$CLAUDE_PLUGIN_ROOT/scripts/install_standard.py"
```

To share with a team, install at project scope and commit `.claude/settings.json`:

```bash
claude plugin install ai-standard@nabeel-standards --scope project
```

## How the context budget works

Three tiers, chosen by when they load:

| Tier | What | Cost |
|---|---|---|
| **Always on** | `AGENTS.md` + `CLAUDE.md` | ~1,750 tok every turn |
| **Path-scoped** | 13 rule sets in `.claude/rules/` | **0** until a matching file is opened |
| **On invoke** | 14 skills, 2 subagents | **0** until you type `/name` |

A rule loads the first time Claude reads, writes or edits a file matching its globs — then stays for
the session. Skills use `disable-model-invocation: true`, so not even their descriptions sit in
context; they load only when you invoke them.

The practical consequence: a single mid-sized source file costs more context than the entire rule
set. Optimise what enters context, not how long your instructions are.

## What's included

**Skills** — grouped by purpose:

| Group | Commands |
|---|---|
| Build | `/implement` `/debug` `/review` |
| Prove | `/eval` `/cost` `/scale` |
| Harden | `/threat-model` `/failure-modes` `/harden` |
| Record | `/adr` `/design` `/status` `/onboard` |
| Setup | `/install-standard` |

**Subagents** — `explorer` (read-only investigation; its file reads stay out of your main context)
and `reviewer` (independent diff review).

**Rules**, each scoped to the paths it applies to: `python` · `api` · `data` · `config` ·
`llm-agents` · `evals` · `tests` · `ml` · `frontend` · `security` · `infra` · `shell` · `docs`.

**Output style** — `terse`, for minimal prose while keeping code, commands and errors exact.
Activate with `/output-style`.

## Why two steps

Claude Code plugins load skills, agents, commands, hooks, MCP servers, LSP servers, output styles and
themes. They do **not** load a `rules/` directory, and the docs state that a `CLAUDE.md` at a plugin
root is not loaded as project context. Skills *do* support `paths:` globs, so rules could in principle
be rewritten as skills — but a skill's description sits in context on every turn unless it is
model-invocation-disabled, and disabling that would defeat path activation.

Keeping the rules as real `.claude/rules/` files preserves a genuine zero until they are needed, at
the cost of one install command per repo. `/install-standard --check` verifies them against a
SHA-256 manifest afterwards, so local drift is visible rather than silent.

## Per-project customisation

`AGENTS.md` ends with a fenced **PER-PROJECT SLOT** — stack, commands, layering, known traps. That
block is the only part you edit per repository; everything above it is portable. The installer never
overwrites an existing `AGENTS.md` or `CLAUDE.md` without `--force`, so your slot is safe on upgrade.

## Checking and upgrading

```bash
python "$CLAUDE_PLUGIN_ROOT/scripts/install_standard.py" --check   # drift report; exit 2 if differences
claude plugin update ai-standard@nabeel-standards                  # new plugin version
```

`--check` prints `MODIFIED` for a locally edited rule, `MISSING` for a deleted one, and `NEW` for a
rule added upstream since you installed. A modified rule is not necessarily wrong — a repo may
legitimately diverge. If the change is an improvement, send it upstream.

**Note the ownership split:** re-running the installer **replaces** rule files, including ones you
edited locally, because rules are owned by the standard. `AGENTS.md` and `CLAUDE.md` are owned by
your project and are never replaced without `--force`. So keep project-specific guidance in
`AGENTS.md`, not in a rule file. Run `--check` before upgrading if you are unsure.

## Local development

```bash
claude --plugin-dir ./ai-standard      # load without installing
claude plugin validate ./ai-standard   # check manifests and all frontmatter
```

Pass `--strict` to `validate` to turn warnings into failures in CI.

## Acknowledgements

The three-state claims vocabulary (**Authored / Verified / Operational**), the "never proceed on a
partial rule set" principle, and the install-plus-hash-manifest distribution pattern are adapted from
[AI-EOS](https://github.com/rkgandhi-cordance/ai-eos) by Rushabh Gandhi, Apache-2.0.

## License

MIT — see [LICENSE](LICENSE).
