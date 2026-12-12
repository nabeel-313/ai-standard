---
paths:
  - "**/train*/**"
  - "**/training/**"
  - "**/features/**"
  - "**/pipelines/**"
  - "**/dags/**"
  - "**/*.ipynb"
  - "**/finetun*/**"
---

# ML and data pipelines
- **Reproducibility is the deliverable.** Seed everything, pin dependencies, and record the full
  config with every run. A result you cannot reproduce is an anecdote.
- **Leakage discipline:** split before any fitting, transforming or imputation. Fit scalers,
  encoders and vocabularies on train only. Split by entity and by time where rows are correlated —
  random splits on grouped or temporal data overstate performance.
- Always report against a **baseline** (majority class, last value, lexical search, current prod model).
  A metric without a baseline is unreadable.
- Choose the metric for the decision being made, and watch the class/segment breakdown, not just the
  aggregate. Report a confidence interval or variance across seeds.
- **Train/serve skew** is the classic production failure: the same transformation code must run in both
  paths. Never reimplement a feature for serving.
- Version data and artifacts, not just code. Record dataset hash, row count and schema per run.
- Pipelines are **idempotent and restartable** — rerunning a step must not duplicate or corrupt. Make
  tasks atomic, partition by logical date, and never depend on wall-clock "now".
- Notebooks are exploration only. Anything reused moves into a module with tests before it is depended
  on. Never import from a notebook; never paste notebook code into a service.
- A shipped model gets a short card: data, intended use, metrics by segment, known limits, retrain trigger.
