# NLP Phase — Claude Context

Global rules (vision, phases, terminology, conventions) are in the repository
root `CLAUDE.md` and are not repeated here. This file covers **only** the NLP
module (`nlp/`).

## 1. Research problem

**Context-Aware Natural Language Mission Updating and Conflict Resolution for
Autonomous UAV Swarms.**

Research question (`spec/00_RESEARCH_AND_DESIGN_DECISIONS.md` §2): can a
context-aware pipeline maintain an explicit UAV mission state across multi-turn
natural-language updates, apply requested changes correctly, resolve or flag
contradictions/ambiguities, and preserve state consistency better than
stateless and rule-based baselines?

Claimed contribution (narrow, measurable): **explicit mission-state tracking +
typed update operations + deterministic conflict validation over multi-turn UAV
mission conversations**, and its evaluation. Natural-language UAV control itself
is *not* claimed as novel (§11 of that spec).

## 2. Architecture

```
Natural language turn
  → parsing/     raw semantic interpretation   (model inference; open vocabulary, e.g. raw_action="scan")
  → context/     reference resolution + canonical normalization  ("scan" → TaskAction.survey;
                 no mapping → UNSUPPORTED_REQUEST; ambiguity → NEEDS_CLARIFICATION)
  → UpdateRequest (canonical; UpdateOperation: ADD | MODIFY | REMOVE | OVERRIDE | CLARIFY | NO_OP)
  → validation/  validity + conflicts          (ValidationOutcome + ConflictType[]; pure rules)
  → state/       deterministic transition      (TransitionOutcome: COMMITTED | NO_CHANGE | NOT_APPLIED)
  → MissionState vN+1   OR   unchanged state + clarification / conflict report
```

Vocabularies are separate concepts (DEC-010): `UpdateOperation` = what is
requested; `ValidationOutcome` = verdict (VALID, NEEDS_CLARIFICATION,
UNSUPPORTED_REQUEST, INVALID_REQUEST); `ConflictType` = why invalid (8 classes);
`TransitionOutcome` = what happened to the state. The contract holds only the
closed canonical ontology (`schema/ontology.py`); raw → canonical normalization
is deterministic data in `context/` (DEC-011).

**Central principle:** the language model never mutates mission state. It emits
a structured semantic interpretation; a deterministic, typed engine applies the
transition and a deterministic validator decides commit vs. reject/clarify.

Package layout (`src/missionstate/`):

| Package | Responsibility | Model inference? |
|---|---|---|
| `schema/` | Pydantic models: `MissionState` (contract `mission-state/v1`), canonical ontology, pipeline enums; later turn semantics / update requests / transition results | no |
| `state/` | Deterministic transition engine, versioning, diff | no |
| `validation/` | Conflict / ambiguity rules as pure functions | no |
| `context/` | Reference/coreference/temporal resolution **and raw → canonical normalization** | no (deterministic first) |
| `parsing/` | Provider-agnostic raw semantic interpretation — interface + adapters (local, hosted, deterministic mock) + prompts | **yes** (isolated) |
| `baselines/` | Rule, transformer, stateless-LLM baselines | yes (isolated) |
| `dataset/` | Structured scenario generator, gold computation, realization, validation replay | realization only |
| `evaluation/` | Metrics, runner, error taxonomy, reports | no |
| `api/` | FastAPI surface (late Phase 1) | no |

Boundary: the phase ends at `MissionState` (`spec/FUTURE_MODULE_INTERFACES.md`).
Spatial/temporal entities are **symbolic** (named zones/routes/windows) — no
geometry, no ROS, no flight, no CV, no MARL, no comms, no edge. Validation
verdicts are mission-semantic consistency, **never** flight feasibility
(DEC-022). Resource assignment is operator-stated only; allocation is Phase 3.

## 3. Dataset requirements (`spec/03_DATASET_SPEC.md`)

- Ground truth pipeline: structured scenario → gold state → gold transition
  (computed by the deterministic engine) → natural-language realization →
  validation replay → human audit sample.
- Never let an LLM invent both an utterance and its label.
- Splits by whole dialogue, fixed seed, generation metadata recorded.
- Required subsets: ambiguous, contradictory, coreference, spatial, temporal,
  priority change, multi-update, long multi-turn, linguistic OOD.
- Data lives in `data/` (git-ignored except `data/frozen/`); generators in `src/missionstate/dataset/`.

## 4. Evaluation requirements (`spec/04_EVAL_SPEC.md`)

Four systems on identical data/protocol: B0 rule baseline, B1 transformer
baseline, B2 stateless LLM, P proposed hybrid. Metrics: intent macro-F1, entity
F1, operation macro-F1, conflict macro-F1 (per class), reference-resolution
accuracy, turn-state accuracy, field-level state F1, state-transition accuracy,
clarification-needed F1, structured-output validity, latency. Ablations A1–A6.
Never a single composite score; never invent results. Outputs in
`experiments/` (git-ignored) with config + seed + model/runtime metadata.

## 5. Dependencies

- Required now: `pydantic>=2`. Dev: `pytest`, `ruff`, `mypy`.
- Declared as optional extras, **not installed until their task starts**:
  `llm` (ollama/httpx client), `baselines` (torch, transformers, scikit-learn),
  `api` (fastapi, uvicorn), `ui` (streamlit), `data` (pandas).
- Dev machine has no GPU, 8 GB RAM, no Ollama (see `docs/ENVIRONMENT_AUDIT.md`).
  No hard coupling to any provider/model (DEC-008 Q8): the same interpreter
  interface must support local model, hosted API, and a deterministic mock.

## 6. Implementation rules

- Everything in `schema/`, `state/`, `validation/`, `context/` is unit-testable
  with no model call.
- Model adapters are behind `parsing` interfaces and tested with fakes; never
  hardcode model outputs to satisfy tests.
- Every committed transition yields an immutable new `state_version` and a
  non-empty diff; a valid request with no effective change is `NO_CHANGE`
  (DEC-014). Engine semantics: `docs/STATE_ENGINE.md`; rules: `docs/VALIDATION.md`; grounding: `docs/CONTEXT.md`; parsing: `docs/PARSING.md`; dataset: `docs/DATASET.md`, frozen protocol: `docs/FINAL_DATASET_PROTOCOL.md`.
- Ambiguity → `NEEDS_CLARIFICATION`, never a guess. Conflicts → `INVALID_REQUEST`,
  never a silent commit. Unmapped concepts → `UNSUPPORTED_REQUEST`, never a
  silent remap. `OVERRIDE` is valid only when it explicitly supersedes an
  existing, uniquely resolved instruction/constraint (never a MODIFY synonym).
- Boundary is enforced by `tests/unit/test_architecture_boundaries.py`: only
  `state/` may construct a `MissionState`.
- Decisions go in `docs/DECISIONS.md`; spec discrepancies in
  `spec/12_SPEC_AUDIT.md`.
- Commands: `uv run pytest -q`, `uv run ruff check .`, `uv run mypy src`.
- Read order for a new task: `spec/README_SPEC.md` → `spec/00` → `01` → `02` →
  `03` → `04` → `09` → `12_SPEC_AUDIT.md` → `docs/DECISIONS.md`.
