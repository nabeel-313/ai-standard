---
paths:
  - "**/*.sh"
  - "**/*.bash"
  - "**/*.ps1"
  - "**/entrypoint*"
  - "**/Makefile"
  - "**/*.mk"
---

# Shell scripts and entrypoints
- **Start every bash script with `set -euo pipefail`.** Without it a failing command is ignored and
  the script reports success — the most common cause of a "deploy worked" that didn't.
- **Quote every variable expansion**: `"$var"`, `"${arr[@]}"`, `"$(cmd)"`. An unquoted path with a
  space silently becomes two arguments. Paths on Windows and macOS have spaces.
- Prefer portable POSIX constructs, and **don't write a platform-locked script for a portable task.**
  A `.ps1` for logic that must also run in Linux CI or on a teammate's Mac is a dead end — write it in
  Python if it needs to run everywhere.
- Scripts are **idempotent and re-runnable**. Check before create, use `mkdir -p`, guard appends so a
  second run doesn't duplicate a line.
- Validate inputs and required env up front, with a clear message naming what is missing. Exit
  non-zero on failure, and use distinct codes when a caller needs to tell failures apart.
- **No secrets in a script, in a `curl` argument, or echoed.** Arguments are visible in the process
  list; read secrets from a file or env at the point of use, and never `set -x` around them.
- Use absolute paths derived from the script's own location
  (`cd "$(dirname "${BASH_SOURCE[0]}")"`), not the caller's working directory.
- Clean up on exit with `trap` for temp files and background processes. Use `mktemp`, never a fixed
  `/tmp` name.
- An entrypoint must handle **SIGTERM** and `exec` the real process so signals reach PID 1 — otherwise
  the container never shuts down gracefully and orchestrators kill it hard.
- Echo what the script is about to do when it is destructive, and require an explicit flag to proceed.
