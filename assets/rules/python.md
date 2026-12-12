---
paths:
  - "**/*.py"
---

# Python
- **Async discipline.** No blocking call inside `async def`: no `requests`, `time.sleep`, sync DB
  drivers, or large file reads. Use the async client, or offload with `asyncio.to_thread`.
- **No import-time side effects.** No client construction, network call, file read or env validation
  at module scope — it breaks test collection, DAG parsing and cold starts. Use a factory or `lru_cache`.
- **Exceptions:** raise the project's own types; never `except:` or `except Exception` without
  re-raising or handling explicitly; never swallow silently. Preserve context with `raise ... from e`.
- **Resources** always via context manager (`with`/`async with`). No manually closed sockets, files,
  sessions or cursors.
- **Typing:** annotate public functions and every model. Prefer `Protocol` for seams over inheritance.
  Avoid `Any` at boundaries. Internal helpers may stay loose.
- **No mutable default arguments.** No module-level mutable state as a cache — use an explicit cache.
- **Logging:** structured, lazy (`logger.info("x %s", v)`), never f-strings carrying secrets or full
  prompts. Log identifiers, not payloads.
- `pathlib` over `os.path`. `enum` over string constants. Dataclass/Pydantic over dict-as-record.
- Guard platform-specific imports (`fcntl`, `pwd`, `resource`, `uvloop`) — they break on Windows.
- Match the file you're editing on `from __future__ import annotations` and on style; don't convert it.
