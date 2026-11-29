# About this snapshot

This repository is a **sanitised snapshot** of the AERIS working tree, not its development history.

## Why there is a single commit

Sprint 1 through Phase 4 were never committed in the original working tree, and that original
history also contained local filesystem paths. Rewriting it would either have shipped a stale tree
or carried personal data forward, so the release is a one-commit snapshot of the complete, current
working tree instead. Reproducibility does not depend on the git history: every experiment
directory carries its own manifest and a `source_snapshot.tar.gz` of the exact source used for
that run.

Built by `nlp/scripts/build_release_snapshot.py`, which re-scans its own output and refuses to
finish if any personal path, handle, key or excluded file survives.

## What was removed

| Removed | Reason |
|---|---|
| `nlp/experiments/logs/ollama_server_session.log` | local model-server log containing filesystem paths |
| `nlp/experiments/superseded/*CRASHED_log.txt` | local run log containing filesystem paths; no evidence value |
| `nlp/human_audit/gold_key.csv` | gold labels for the benchmark audit; must never reach an annotator |
| `nlp/human_audit/assignment/*_key_PRIVATE.csv` | maps blind item ids to benchmark turns and marks the repeats |
| `nlp/var/**` | private author confirmations, privacy terms, local session database |
| `.DS_Store`, `*.sqlite3`, `.env`, `*.pem`, `*.key`, caches, virtual environments | local or sensitive by nature |
| `nlp/data/processed/final_v1_candidate*` | rejected dataset candidates, already git-ignored |

Five documents had a local username or account handle replaced with `aeris-user`:
`nlp/FINAL_RESEARCH_AUDIT.md`, `nlp/docs/B1_FEASIBILITY.md`,
`nlp/docs/FINAL_DATASET_GENERATION_REPORT.md`, `nlp/docs/HUMAN_AUDIT_PROTOCOL.md`,
`nlp/docs/PROJECT_COMPLETION_BASELINE.md`.

The four removed human-study files stay with the researchers. Study 2 cannot be analysed from this
snapshot alone, by design.

## What was kept, and why

Source, tests, scripts, analyses, the frozen synthetic benchmark (`final_v1`), all experiment
records with their manifests and source snapshots, documentation and the manuscript versions. No
model weights are included; Qwen3-4B is installed separately by the user.

The manuscript files under `nlp/paper/` carry the author block, including names and institutional
email addresses. That is the authors' own attribution on their own paper. **It is one reason this
repository must stay private until the authors confirm the author list and release terms.**

## Status

Proprietary research, no licence granted — see `LICENSE`. Not published, not peer reviewed.
