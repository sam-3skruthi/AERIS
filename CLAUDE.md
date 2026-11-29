# UAV Swarm Research Project — Global Claude Context

This file holds **project-wide** context only. Module-specific context lives in
each module's own `CLAUDE.md` (currently `nlp/CLAUDE.md`). Do not duplicate
module detail here.

## 1. Vision

A long-term research programme toward a **mission-aware autonomous UAV swarm**:
an operator describes and revises a mission in natural language; the swarm
perceives, coordinates, communicates, and executes under edge constraints.

The programme is deliberately built as **independent research modules** that are
integrated only at the end. Each module must stand on its own as a researchable,
implementable, testable, and evaluable unit.

## 2. Phase roadmap

| Phase | Module dir        | Topic                                          | Status  |
|-------|-------------------|------------------------------------------------|---------|
| 1     | `nlp/`            | Natural-language mission intelligence          | CURRENT |
| 2     | `ipcv/`           | Image processing / computer vision             | Planned |
| 3     | `ml/`             | ML / MARL / swarm intelligence                 | Planned |
| 4     | `communication/`  | Drone-to-drone communication                   | Planned |
| 5     | `edge/`           | Edge intelligence                              | Planned |
| 6     | `integration/`    | Final system integration                       | Planned |

Authoritative status: `PROJECT_PHASE_ROADMAP.md` and `PROJECT_STATUS.md`.

## 3. Modular-development philosophy

- **One phase at a time.** Work only inside the current phase's module directory
  unless the task explicitly concerns global documentation or the cross-module
  contract.
- **Never pull a later phase forward** to make a demo look complete. Phase 1
  must not contain ROS, MAVLink, flight control, cameras, VLM/VLA, MARL, radio
  networking, or edge deployment code.
- **Modules communicate only through explicit, versioned, typed contracts.**
  A module's phase ends at its contract, not at "the system works".
- **Each module owns its own** specs, tests, datasets, experiments, and
  decision log. Future-module directories contain only a README until their
  phase starts.

## 4. Integration philosophy

- Contracts are defined by the *producing* module and published as a versioned
  schema (`<name>/vN`) plus JSON Schema export. See
  `docs/integration/README.md` and `nlp/spec/FUTURE_MODULE_INTERFACES.md`.
- Consumers may only depend on the published contract, never on producer
  internals.
- Breaking a contract requires a new major version and an ADR.
- The integration phase composes contracts; it does not redesign modules.

## 5. Global research principles

- Research before architecture claims; cite evidence.
- Never claim novelty without evidence; never invent results.
- Ground truth must be independent of the model under evaluation.
- Baselines, proposed methods, ground truth, and evaluation are separated.
- Report per-category metrics; never hide weak categories behind an average.
- Prefer deterministic, reproducible experiments (fixed seeds, pinned configs,
  saved raw outputs).
- Record every important architecture decision as an ADR.

## 6. Common terminology

| Term | Meaning |
|------|---------|
| **Mission state** | The explicit, typed, versioned representation of what the swarm is supposed to do. Produced by Phase 1; consumed by later phases. |
| **Turn** | One operator utterance in a multi-turn conversation. |
| **Update operation** | A typed change request: `ADD`, `MODIFY`, `REMOVE`, `OVERRIDE`, `CLARIFY`, `NO_OP`. |
| **Transition** | The deterministic application of an update to a mission state, producing a new state version or a rejection/clarification. |
| **Conflict** | A machine-detectable inconsistency between an update and the current state or hard constraints. |
| **Clarification** | A question returned to the operator instead of a state change. |
| **Contract** | A versioned, typed, documented interface between modules. |
| **ADR** | Architecture Decision Record. |

## 7. Repository-wide conventions

- Python-first research stack; Python ≥ 3.11; typed code (Pydantic v2 models,
  type hints on public functions).
- Separate **model inference** from **deterministic business logic**.
- Datasets, configs, and experiment outputs live outside `src/`.
- Tests: `pytest`; lint: `ruff`; types: `mypy`. Never weaken a test to make it
  pass; fix root causes. Every bug fix adds a regression test.
- Add dependencies only when actually required; keep optional stacks behind
  extras.
- Do not hardcode model responses to satisfy tests.
- Never commit secrets; `.env.example` only.
- Decision logs: global `docs/decisions/`, module-level `<module>/docs/DECISIONS.md`.

## 8. Workflow

`INVESTIGATE → PLAN → IMPLEMENT → TEST → REVIEW → DOCUMENT`.
Stop after each approved task and report; do not auto-start the next task.

## 9. Claude Code workspace

- Root `.claude/` = project-wide agents/commands (researcher, architect,
  reviewer; plan/implement/test/review/research/status).
- `nlp/.claude/` = NLP-phase agents/commands. Note: nested `.claude/` is only
  loaded when Claude Code is launched with `nlp/` as the working directory.
