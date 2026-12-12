#!/usr/bin/env python3
"""Install the AI Engineering Standard into a repository.

A Claude Code plugin cannot ship `.claude/rules/` or AGENTS.md/CLAUDE.md -- only
skills, agents and output styles load from a plugin. Those three arrive with the
plugin automatically; this script copies the remaining pieces into a repo.

Usage (from the repo you want to set up):
    python <plugin>/scripts/install_standard.py
    python <plugin>/scripts/install_standard.py --check      # report drift, change nothing
    python <plugin>/scripts/install_standard.py --force      # overwrite AGENTS.md / CLAUDE.md

AGENTS.md and CLAUDE.md are never overwritten without --force: AGENTS.md holds a
per-project slot you are expected to edit.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
MANIFEST_NAME = ".ai-standard.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def plan(target: Path) -> list[tuple[Path, Path, bool]]:
    """Return (source, destination, protected) triples."""
    items: list[tuple[Path, Path, bool]] = []
    for rule in sorted((ASSETS / "rules").glob("*.md")):
        items.append((rule, target / ".claude" / "rules" / rule.name, False))
    for root_doc in ("AGENTS.md", "CLAUDE.md"):
        src = ASSETS / root_doc
        if src.exists():
            items.append((src, target / root_doc, True))
    return items


def check(target: Path) -> int:
    manifest_path = target / MANIFEST_NAME
    if not manifest_path.exists():
        print(f"not installed: no {MANIFEST_NAME} in {target}")
        return 1
    recorded = json.loads(manifest_path.read_text(encoding="utf-8")).get("files", {})
    drift = 0
    for rel, expected in sorted(recorded.items()):
        dest = target / rel
        if not dest.exists():
            print(f"MISSING  {rel}")
            drift += 1
        elif sha256(dest) != expected:
            print(f"MODIFIED {rel}")
            drift += 1
    for src, dest, _ in plan(target):
        rel = dest.relative_to(target).as_posix()
        if rel not in recorded:
            print(f"NEW      {rel}  (available, not yet installed)")
            drift += 1
    print("in sync" if not drift else f"{drift} difference(s)")
    return 0 if not drift else 2


def install(target: Path, force: bool) -> int:
    if not ASSETS.is_dir():
        print(f"error: assets not found at {ASSETS}", file=sys.stderr)
        return 1
    recorded: dict[str, str] = {}
    for src, dest, protected in plan(target):
        rel = dest.relative_to(target).as_posix()
        if dest.exists() and protected and not force:
            print(f"kept     {rel}  (exists; --force to replace)")
            recorded[rel] = sha256(dest)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        recorded[rel] = sha256(dest)
        print(f"wrote    {rel}")
    (target / MANIFEST_NAME).write_text(
        json.dumps({"version": "1.0.0", "files": recorded}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote    {MANIFEST_NAME}")
    print("\nNext: edit the PER-PROJECT SLOT at the bottom of AGENTS.md (stack, commands, layering, traps).")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Install the AI Engineering Standard into a repo.")
    ap.add_argument("--target", default=".", help="repo root (default: current directory)")
    ap.add_argument("--check", action="store_true", help="report drift and exit")
    ap.add_argument("--force", action="store_true", help="overwrite AGENTS.md and CLAUDE.md")
    args = ap.parse_args()

    target = Path(args.target).resolve()
    if not target.is_dir():
        print(f"error: {target} is not a directory", file=sys.stderr)
        return 1
    print(f"target: {target}\nassets: {ASSETS}\n")
    return check(target) if args.check else install(target, args.force)


if __name__ == "__main__":
    raise SystemExit(main())
