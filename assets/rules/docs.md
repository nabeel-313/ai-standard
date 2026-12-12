---
paths:
  - "docs/**"
  - "**/README.md"
  - "**/CONTRIBUTING.md"
  - "**/*.adr.md"
  - "**/adr/**"
  - "**/decisions/**"
  - "**/design/**"
---

# Documentation
- **Write for the reader who is stuck**, not for the author who already knows. State the problem
  before the solution, and lead with what the reader must do.
- Every claim about the system is **verifiable or marked as intent**. Distinguish what exists from
  what is planned — use the Authored / Verified / Operational vocabulary where status matters. A doc
  that describes aspiration as fact is worse than no doc.
- **Commands must be copy-pasteable and actually run.** No placeholder that silently fails, no
  `cd /path/to/project`. If a command needs a value, say where to get it.
- Prefer the shortest doc that works. Delete rather than deprecate; a stale section is read as current
  and costs more than the gap it filled.
- Record **why**, not what. The code already says what it does; the doc exists for the constraint, the
  rejected alternative, and the consequence.
- Date anything time-sensitive, and name an owner for anything that must stay accurate. An undated
  status claim is unmaintainable.
- Link to the source of truth instead of copying it. Duplicated facts drift silently.
- One diagram beats three paragraphs for structure and flow. Keep it in text (Mermaid) so it reviews
  in a diff.
- No secrets, internal hostnames, real tokens, or personal contact details in examples — docs get
  published and indexed. Use obvious placeholders.
- Headings are navigation: scannable, parallel in form, and honest about the content beneath them.
