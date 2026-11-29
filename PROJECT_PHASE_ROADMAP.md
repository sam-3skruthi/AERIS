# Project Phase Roadmap

| Phase | Module | Status | Entry criterion | Exit criterion |
|---|---|---|---|---|
| 1 | `nlp/` — NLP / Mission Intelligence | **CURRENT** | Specs audited (done 2026-09-20) | `mission-state/v1` contract frozen; four-system evaluation reproducible; acceptance tests pass |
| 2 | `ipcv/` — Computer Vision | Planned | Phase 1 contract frozen | Perception contract published |
| 3 | `ml/` — ML / MARL / Swarm Intelligence | Planned | Phase 1 contract frozen | Allocation/policy contract published |
| 4 | `communication/` — Drone-to-Drone Communication | Planned | Message contracts from 1–3 defined | Comms contract published |
| 5 | `edge/` — Edge Intelligence | Planned | Phases 1–4 contracts frozen | Deployment profile published |
| 6 | `integration/` — Final Integration | Planned | All contracts frozen | End-to-end evaluation |

Rules:

- Do not implement a later phase inside an earlier module.
- A phase is "done" when its contract is frozen and its evaluation is
  reproducible — not when a demo looks complete.
- Phase status changes are recorded in `PROJECT_STATUS.md` with a date.
