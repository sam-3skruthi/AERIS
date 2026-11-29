# Specification Audit — Phase 1 (NLP)

_Audit date: 2026-09-20. Scope: every file in `nlp/spec/`, the root project
docs, and the `.claude/` setup. Nothing in the research problem was rewritten;
where a resolution was adopted it is recorded in `docs/DECISIONS.md` and
referenced below. Items marked **OPEN** require owner approval._

Severity: **H** = blocks correct implementation or invalidates evaluation;
**M** = causes inconsistent implementation if unresolved; **L** = cosmetic.

---

## A. Contradictions between specification files

| # | Sev | Finding | Files | Resolution |
|---|---|---|---|---|
| A1 | H | **Three different mission-state schemas.** Project brief: `schema_version, mission_id, active_tasks, priorities, constraints, spatial_relations, temporal_constraints, resources, state_version`. TRD §4: `mission_id, version, objective, tasks[{task_id,action,target,priority,status,fallback}], constraints, time_windows, dependencies, resources, references, metadata`. Dataset spec: `state_after: {}` (unspecified). | brief, `02_TRD.md` §4, `03_DATASET_SPEC.md` §3 | **DEC-001**: single canonical `mission-state/v1` unifying both (see `FUTURE_MODULE_INTERFACES.md`). Placeholder model implemented in `schema/mission_state.py`. Field-level detail is **OPEN** for approval before freezing. |
| A2 | H | **Two package layouts.** `08_REPO_STRUCTURE.md` prescribes `domain/ context/ llm/ baselines/ data/ evaluation/ api/ persistence/` with docs in `docs/PRD.md` etc.; the delivered scaffold had `schema/ state/ validation/ context/ resolution/ parsing/ baselines/ evaluation/ api/` and specs in `spec/NN_*.md`. `context/` and `resolution/` overlapped. `AGENTS.md` referenced `docs/RESEARCH_DECISIONS.md` etc. which do not exist. | `08`, `AGENTS.md`, scaffold | **DEC-002**: adopt the pipeline-aligned layout (`schema/ state/ validation/ context/ parsing/ baselines/ dataset/ evaluation/ api/`), drop `resolution/`, keep `spec/` as the doc location, fix `AGENTS.md` paths, move `AGENTS.md` to module root as `08` requires. `08_REPO_STRUCTURE.md` is now **superseded** by `README.md` + `CLAUDE.md` §2 (left in place, marked below). |
| A3 | M | Operation naming: `00` §8 says "NO_OP / ACKNOWLEDGE"; every other file says `NO_OP`. | `00` | Standardise on `NO_OP` (enum in `schema/enums.py`). |
| A4 | M | Conflict taxonomy differs: `00` §9 lists 9 classes (incl. "unsupported/out-of-schema"); PRD FR-06 lists 8 (omits it); TRD §7 gives only example rules; dataset scenario families cover a subset. | `00`, `01`, `02`, `03` | **Superseded by DEC-010**: 8-class `ConflictType` (why invalid) separated from `ValidationOutcome` (verdict); `UNSUPPORTED_REQUEST` is an outcome, not a conflict. Every conflict class must have ≥1 dataset scenario family and ≥1 pure rule before the validator is "done". |
| A5 | H | **Intent taxonomy undefined.** PRD/eval require "intent accuracy/macro-F1"; examples use `create_mission`, `modify_mission` only. No closed set exists, and "intent" is not distinguished from "operation" — as written they would be near-duplicates, making a separate metric meaningless. | `01` FR-03, `02` §5, `03` §3, `04` §3 | **OPEN (Q1)**: define `Intent` as the communicative act (e.g. `instruct`, `revise`, `cancel`, `acknowledge`, `query`, `answer_clarification`, `other`) orthogonal to `UpdateOperation`, or drop the intent metric. Must be decided before the dataset generator. |
| A6 | H | **CLARIFY overlaps with `needs_clarification` and with "conflict → no commit".** For acceptance A5 (ambiguous "that one") the gold could be `operation=CLARIFY` or `operation=MODIFY, needs_clarification=true`. Label ambiguity here directly corrupts operation macro-F1 and clarification F1. | `01` FR-05/09, `02` §5–6, `03` §3, `09` A5 | **DEC-003 (provisional)**: `UpdateOperation` = what the operator *asked for* (the six values, CLARIFY reserved for turns whose operation itself is undeterminable); a separate `TransitionOutcome` = `COMMITTED / REJECTED_CONFLICT / CLARIFICATION_REQUESTED / NO_CHANGE` decided by the engine+validator. Gold records both. **OPEN (Q2)** for confirmation, since it adds a field the brief does not list. |
| A7 | M | **MODIFY vs OVERRIDE boundary is not operational.** TRD: OVERRIDE = "replace an earlier instruction when the language explicitly changes precedence". The running example "Actually, prioritize Zone C" could be MODIFY (priority) or OVERRIDE (supersedes). Zone C is not in the state, so it may even be ADD. Dataset labels will be inconsistent without a decision table. | `02` §6, `00` §10, `09` A7 | **OPEN (Q3)**: proposed rule — OVERRIDE applies only when the turn explicitly supersedes an *existing constraint or instruction* using precedence language and the target resolves; otherwise MODIFY/ADD. A decision table must be written into the schema doc before labelling. |
| A8 | M | `09` A9 is titled "Temporal conflict" but its expected outcome is a plain MODIFY with no conflict. | `09` | Retitle to "Temporal window replacement"; add a genuine temporal-conflict case (overlapping exclusive windows) when acceptance tests are implemented. |
| A9 | L | `05` says "document the decision in `DECISIONS.md`" without a path; `08` puts it in `docs/`. | `05`, `08` | `nlp/docs/DECISIONS.md` created. |
| A10 | L | Project brief lists `FUTURE_MODULE_INTERFACES.md` and `PROJECT_PHASE_ROADMAP.md`; neither existed (`PROJECT_ROADMAP.md` did). | brief, scaffold | Created `spec/FUTURE_MODULE_INTERFACES.md`; renamed root roadmap. |

## B. Missing requirements / research gaps

| # | Sev | Finding | Resolution |
|---|---|---|---|
| B1 | H | **Entity F1 needs span annotations** (`04` §3 "entity spans/types"), but the generation pipeline realizes utterances via an LLM/templates *after* gold is fixed, so token spans are unknown unless aligned afterwards. | **OPEN (Q4)**: either (a) define entity F1 at the *typed-value* level (set of (type, canonical value) pairs — robust to paraphrase), or (b) restrict realization to templates with span tracking + LLM paraphrase only for OOD sets. Recommend (a). |
| B2 | H | **Transformer baseline (B1) cannot produce state metrics** — it predicts intent + entities only, so turn-state accuracy, transition accuracy, and conflict F1 are undefined for it, breaking "all systems, same protocol". Same issue partially for B2 (stateless LLM "may not perform context-aware state mutation" is ambiguous). | **OPEN (Q5)**: define every system as a *turn interpreter* producing the same `TurnSemantic`, then feed all four into the **same** deterministic engine + validator for state metrics. "Stateless" then means the interpreter does not see state/history. Ablation A2 (remove deterministic engine) is a separate arm. |
| B3 | M | **Clarification-answer turns are not modelled.** After the system asks a clarification, the operator's next turn ("the north one") must be interpreted relative to the pending question. Neither the turn schema nor the dataset spec has a pending-clarification slot. | Add `pending_clarification` to session context and an `answer_clarification` scenario family; record in DEC log when the turn schema is designed. |
| B4 | M | Gold for rejected/clarify turns: `03` says "gold state after each *accepted* turn" — state for non-accepted turns must be explicitly `state_before` (unchanged). | Made explicit in `FUTURE_MODULE_INTERFACES.md` §Invariants. |
| B5 | M | **Temporal representation undefined** (absolute clock "10:00–11:00", relative "for 30 seconds", ordinal "after task C"). | **OPEN (Q6)**: recommend mission-relative seconds + optional ISO-8601 absolute; ordering constraints expressed as dependencies, not time windows. |
| B6 | M | **Spatial representation undefined**; nothing states that Phase 1 is symbolic-only. | **DEC-004**: symbolic named entities (`zone`, `route`, `waypoint`, `structure`) with kind + name + optional attributes; no coordinates. Geometry is a later-phase concern. |
| B7 | M | **Circularity acknowledged but not stated**: gold transitions are computed by the *same* deterministic engine used in the proposed system. This is acceptable — it means state metrics measure interpretation + resolution quality with the engine held fixed — but it must be stated in the eval methodology, and the engine itself needs independent unit tests + human-audited hard cases. | Recorded in **DEC-005**. |
| B8 | M | Evaluation `04` §6 requires ≥3 runs for LLM systems; with 2 000 dialogues × ~5 turns × (B2 + P + 6 ablations) on a CPU-only 8 GB machine this is infeasible (see `docs/ENVIRONMENT_AUDIT.md`). | **OPEN (Q7)**: define an LLM evaluation subsample (stratified by scenario family) and report full-set results only for B0/B1, or secure a GPU/hosted runtime. |
| B9 | M | Human-audit requirement (`03` §6 D, §9) has no protocol (sample size, annotator, agreement measure). | Add audit protocol to `03` before dataset generation (sample ≥ N per family, single annotator + self-consistency check documented as a limitation if no second annotator). |
| B10 | L | No PRD requirement for **schema/state migration** across `state_version` history when the contract version changes. | Out of Phase 1 MVP; noted in contract doc. |
| B11 | L | `11_RESEARCH_REFERENCES.md` citations (several dated 2026) were **not verified in this session** (no web access used). They must be checked before any write-up. | Listed as a to-do in `docs/DECISIONS.md`. |

## C. Unrealistic assumptions / environment

| # | Sev | Finding | Resolution |
|---|---|---|---|
| C1 | H | Spec assumes Ollama + Qwen3-4B locally. Dev machine: no Ollama, no GPU, 8 GB RAM, dual-core i3. A 4B Q4 model fits (~2.5–3 GB) but will be slow (single-digit tok/s); fine-tuning the transformer baseline is CPU-only (tiny encoders only). | `docs/ENVIRONMENT_AUDIT.md`. Provider interface stays model-agnostic; default dev model **OPEN (Q8)** (smaller local model vs hosted API behind the same interface). |
| C2 | M | Dataset scale (2 000 dialogues MVP, 8–15 k research) plus manual audit is ambitious for one researcher; not a blocker but drives Q7/B9. | Start at 100–300 dialogues for pipeline validation (`06` Prompt 5 already says 100). |
| C3 | L | TRD says Python 3.11+; machine has 3.13.7. Compatible with pydantic 2.12; torch 2.11/transformers 5.15 are already installed globally, which is fine but the project uses its own venv. | `requires-python = ">=3.11"`. |

## D. Unnecessary dependencies (for the current stage)

TRD §1 lists FastAPI, Uvicorn, SQLModel/SQLite, PyTorch, Transformers,
scikit-learn, pandas, numpy, Streamlit. **None** is needed for the deterministic
core. `pyproject.toml` requires only `pydantic`; the rest are declared as
optional extras and installed when their task starts (**DEC-006**).

## E. Missing tests / quality configuration

- No `pyproject.toml`, no test configuration, no lint/type configuration
  existed. Created: `pyproject.toml` (pytest, ruff, mypy config), `tests/conftest.py`,
  contract tests in `tests/unit/test_mission_state_contract.py`.
- `09_ACCEPTANCE_TESTS.md` has no machine-readable form; each A-case must become
  a test in `tests/acceptance/` when the engine exists (A1–A4, A8, A11 first).
- No property-based tests planned for the engine (idempotence of NO_OP,
  version monotonicity, diff round-trip). Recommended when `state/` is built.

## F. Reproducibility problems

- `.claude/settings.json` deny rules used raw strings (`"rm -rf /"`), not the
  `Bash(...)` matcher syntax — they would not have matched. Fixed.
- Agent/command files lacked frontmatter (`name`, `description`), so they were
  not valid Claude Code subagents/commands. Fixed.
- Repository was not a git repository; now initialised (no commits made).
- Empty `skills/*/.gitkeep` directories were noise; removed.
- Model/runtime metadata recording for paraphrase generation is required by
  `03` §10 but no field existed anywhere — added to `data/README.md` and the
  contract doc.

## G. Architectural inconsistencies / phase boundaries

| # | Sev | Finding | Resolution |
|---|---|---|---|
| G1 | M | **OVERRIDE is a soft spot in the "LLM never mutates state" principle**: if the interpreter emits `OVERRIDE`, a hard conflict is bypassed. | Rule adopted in `CLAUDE.md` §6: the validator must deterministically confirm that the overridden constraint/instruction exists and is the resolved target before an OVERRIDE can commit; otherwise it is rejected/clarified. |
| G2 | L | Nested `nlp/.claude/` is only loaded when Claude Code runs with `nlp/` as cwd; the root `.claude/` is not loaded in that case. Root and NLP agents therefore intentionally overlap (researcher/architect/reviewer). | Documented in root `CLAUDE.md` §9. |
| G3 | L | Phase boundaries are otherwise consistent across all files: no CV/ROS/MARL/comms/edge leakage found in the specs. `01` §5 includes API + web demo in scope — these are late-Phase-1 items, not scope creep. | None. |
| G4 | L | `08_REPO_STRUCTURE.md` is now superseded (see A2). | Header note added to `08`. |

## H. Outstanding questions for the owner

**Update 2026-09-20: Q1–Q8 LOCKED (DEC-008). Q9 contract review APPROVED with amendments (DEC-009/010/011). All questions closed.**

| Q | Question | Recommendation |
|---|---|---|
| Q1 | Keep a separate **intent** label/metric? If so, which closed set? | Keep, as communicative-act enum orthogonal to operation (A5). |
| Q2 | Accept the `UpdateOperation` (requested) vs `TransitionOutcome` (engine result) split? | Yes (A6). |
| Q3 | Accept the OVERRIDE decision rule? | Yes, with a written decision table before labelling (A7). |
| Q4 | Entity F1 at typed-value level rather than token spans? | Yes (B1 a). |
| Q5 | All four systems share the deterministic engine for state metrics? | Yes (B2). |
| Q6 | Temporal representation: mission-relative seconds + optional absolute? | Yes (B5). |
| Q7 | LLM evaluation on a stratified subsample given CPU-only hardware? | Yes, unless GPU/hosted runtime is provided (B8). |
| Q8 | Default dev model: small local (e.g. ~1.5–2B) via Ollama, or hosted API behind the same interface? | Decide before the parsing adapter task (C1). |
| Q9 | Freeze `mission-state/v1` field list as drafted in `FUTURE_MODULE_INTERFACES.md`? | Review and approve/amend before the state engine is built on it. |
