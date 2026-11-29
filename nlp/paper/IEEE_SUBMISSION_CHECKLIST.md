# IEEE conference submission checklist (status as of 2026-11-23)

| Item | Status |
|---|---|
| IEEEtran conference class | DONE (`\documentclass[conference]{IEEEtran}`; compiled with Tectonic → `paper/build/manuscript.pdf`) |
| Compiles without errors | DONE (layout warnings only: under/overfull boxes) |
| Page limit / venue template check | NOT DONE (no target venue chosen; official venue template/length not verified) |
| Author names, affiliations, ORCID, funding, ethics, data-availability statements | NOT DONE (placeholders; anonymisation depends on venue) |
| All references verified | PARTIAL: 9 entries fetched and abstracts read; full texts not read; no systematic review |
| Related work adequate | NOT DONE (limited search; see `related_work_matrix.md`) |
| Figures (architecture diagram, result plots) | NOT DONE (tables only) |
| Results fully traceable | DONE (`evidence_ledger.md`, generated tables) |
| Human evaluation | NOT DONE |
| Independent challenge set | NOT DONE |
| Strong baselines (transformer B1, other LLMs) | NOT DONE |
| Statistical rigor (multiple seeds/models, full-split LLM runs) | NOT DONE (single seed/model; 48-dialogue LLM subset; McNemar + Wilson only) |
| Reproducibility package | DONE for software/data checks (`docs/REPRODUCING.md`); LLM outputs may vary by hardware |
| Code/data release licence statement | NOT DONE (project licence is "Proprietary-Research") |
| Claims restricted to evidence | DONE by construction; re-read before submission |
