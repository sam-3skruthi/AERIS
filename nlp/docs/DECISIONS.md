# NLP Module Decision Log

Module-level decisions for `nlp/`. Global ADRs are in `../docs/decisions/`.
Format: `DEC-NNN — title` / status / date / context / decision / consequences.
Spec discrepancies that motivated a decision are cross-referenced to
`spec/12_SPEC_AUDIT.md`.

---

## DEC-001 — Single canonical `mission-state/v1` contract (Accepted, provisional fields) — 2026-09-20

**Context.** Three incompatible mission-state sketches existed (audit A1).
**Decision.** One Pydantic model `MissionState` in `schema/mission_state.py`
with `schema_version="mission-state/v1"`, unifying the brief's and the TRD's
fields; documented in `spec/FUTURE_MODULE_INTERFACES.md`; JSON Schema committed
under `spec/schemas/` with a drift test.
**Consequences.** Field list is provisional until the owner approves (Q9).
Additive changes only afterwards; breaking changes → v2 + ADR.

## DEC-002 — Pipeline-aligned package layout (Accepted) — 2026-09-20

**Context.** `08_REPO_STRUCTURE.md` and the scaffold disagreed (audit A2).
**Decision.** `src/missionstate/{schema,state,validation,context,parsing,baselines,dataset,evaluation,api}`.
`resolution/` removed (merged into `context/`). Specs stay in `spec/`;
`AGENTS.md` at module root. `08_REPO_STRUCTURE.md` marked superseded.
**Consequences.** Each package maps to one pipeline stage; model inference is
confined to `parsing/` and `baselines/` (and paraphrase realization in `dataset/`).

## DEC-003 — Separate requested operation from transition outcome (Accepted, locked by owner Q2) — 2026-09-20

**Context.** `CLARIFY` as an operation overlaps with `needs_clarification` and
with conflict rejection (audit A6), making gold labels ambiguous.
**Decision (provisional).** `UpdateOperation` (ADD/MODIFY/REMOVE/OVERRIDE/
CLARIFY/NO_OP) = what the operator asked for, produced by interpretation.
`TransitionOutcome` (COMMITTED / REJECTED_CONFLICT / CLARIFICATION_REQUESTED /
NO_CHANGE) = what the deterministic engine + validator decided. Gold records
both. Both enums exist in `schema/enums.py`; `TransitionOutcome` is marked
provisional pending Q2.
**Consequences.** Operation macro-F1 measures interpretation; clarification F1
and conflict F1 measure the outcome. No overlap.

## DEC-004 — Spatial entities are symbolic in Phase 1 (Accepted) — 2026-09-20

**Context.** No spec stated how zones/routes are represented (audit B6).
**Decision.** `SpatialEntity{entity_id, kind, name, aliases, attributes}`; no
coordinates. Geometry is attached by later phases via `entity_id`.
**Consequences.** Spatial conflicts in Phase 1 are symbolic (e.g. "avoid Z" vs
"enter Z"), never geometric.

## DEC-005 — Gold transitions are computed by the shared deterministic engine (Accepted) — 2026-09-20

**Context.** Audit B7: the engine that produces gold is the engine inside the
proposed system.
**Decision.** Accept this deliberately: state-level metrics measure the quality
of semantic interpretation + context resolution with the engine held fixed
across all systems (pending Q5). The engine is validated independently by unit
tests, property tests, and human-audited hard cases. This must be stated in the
evaluation methodology.
**Consequences.** Ablation A2 (remove deterministic validation) is measured
against engine-derived gold, which is exactly the intended comparison.

## DEC-006 — Minimal dependencies; heavy stacks as optional extras (Accepted) — 2026-09-20

**Context.** TRD lists FastAPI, SQLModel, torch, transformers, sklearn, pandas,
streamlit; none needed for the deterministic core (audit D).
**Decision.** `pyproject.toml` requires `pydantic>=2` only. Extras: `dev`,
`llm`, `baselines`, `api`, `ui`, `data`. An extra is installed only when the
task that needs it starts, and the install is recorded here.
**Consequences.** Fast, reproducible setup; no unused heavy dependencies.

## DEC-007 — Immutable state values; transitions return new objects (Accepted) — 2026-09-20

**Decision.** `MissionState` and its sub-models are frozen Pydantic models with
`extra="forbid"`. The future engine produces a new `MissionState` per
committed transition and never mutates in place.
**Consequences.** Version history is a list of values; diffs are pure
functions of two values; tests can compare by equality.

## DEC-008 — Owner-locked decisions on audit questions Q1–Q8 (Accepted) — 2026-09-20

Locked by the project owner after reviewing `spec/12_SPEC_AUDIT.md`:

| Q | Decision |
|---|---|
| Q1 | **Communicative intent is a separate label** from `UpdateOperation`. Closed `Intent` enum to be defined with the turn schema. |
| Q2 | `UpdateOperation` = what the instruction *requests*; `TransitionOutcome` = what the deterministic engine *decided happened*. |
| Q3 | `OVERRIDE` is valid **only** when the instruction explicitly supersedes an existing, resolved instruction or constraint. Never a synonym for `MODIFY`. Decision table required before labelling. |
| Q4 | **Typed-value / entity-level F1 is the primary entity metric.** Span-F1 may be supplementary where meaningful, never the only entity metric. |
| Q5 | All comparable systems normalise their output into the common `UpdateRequest` representation and pass through the **same deterministic engine** for state-level evaluation. |
| Q6 | Temporal values are **mission-relative** with **optional absolute ISO-8601** timestamps. No premature dependence on wall-clock time. |
| Q7 | LLM evaluation uses a **stratified subset** initially; the subset composition must be reported and reproducible (seeded, by scenario family). |
| Q8 | **No hard coupling to Ollama or any single provider/model.** A provider/model abstraction supports local model, hosted API, and a deterministic mock backend. Changing the model must never require touching the state engine. |

**Consequences.** Q1/Q2 shape the turn schema; Q3 shapes the validator's OVERRIDE guard; Q4/Q5/Q7 shape `evaluation/`; Q6 shapes `TemporalConstraint`; Q8 shapes `parsing/` (interface + adapters + mock).

## DEC-009 — `mission-state/v1` contract amendments (Accepted with owner amendments) — 2026-09-20

Owner approved R1, R2, R5, R6, R7; approved R3 with a precise invariant; amended R4.

| # | Decision (as applied) |
|---|---|
| R1 | Global id uniqueness across all id-bearing lists (I3). Id prefix convention documented. |
| R2 | `Constraint.active` + `overridden_by_turn` replaced by `Constraint.status: active / overridden / cancelled`. Override provenance lives in the NLP-internal transition record. `metadata` kept, marked informational. |
| R3 | `TemporalConstraint` supports relative start/end, relative start + duration, absolute tz-aware start/end (and absolute start + duration, duration alone). **Invariant I6**: exactly one anchor system; `duration_s` excludes `end_s` and `absolute_end` (at most one terminating boundary); `t = 0` = mission start; no wall-clock dependency for relative reasoning. |
| R4 (amended) | Closed canonical ontology in the contract (`schema/ontology.py`: `TaskAction`, `ConstraintKind`, `SpatialKind`, `SpatialRelationKind`, `ResourceKind`), **but** the interpreter is not limited to it — see DEC-011. |
| R5 | `Task.parameters` extension point added. |
| R6 | Fallbacks are represented only as `Task.role = backup`; no `fallback_route` constraint kind. |
| R7 | REMOVE ⇒ `status = cancelled`, task persists, never reactivated (re-adding creates a new id). Priority ranks: ~~contract invariant~~ — **superseded by DEC-013**: ties are representable; tie policy is validation logic. `Resource.assigned_task_ids` = operator-stated assignment, not allocation. |

## DEC-010 — Conflict taxonomy is separate from validation outcome (Accepted, owner-directed) — 2026-09-20

**Context.** The earlier 9-class `ConflictType` mixed "why a request conflicts
with the state" with "the request is unsupported / unresolvable".
**Decision.**
- `ConflictType` (why invalid): `task_conflict, constraint_conflict,
  priority_conflict, temporal_conflict, spatial_conflict, dependency_conflict,
  resource_conflict, reference_conflict`.
- `ValidationOutcome` (verdict): `VALID, NEEDS_CLARIFICATION,
  UNSUPPORTED_REQUEST, INVALID_REQUEST`.
- `TransitionOutcome` (what happened to the state): `COMMITTED, NO_CHANGE,
  NOT_APPLIED`. Mapping: `VALID` + state-changing op → `COMMITTED`; `VALID` +
  `NO_OP` → `NO_CHANGE`; otherwise `NOT_APPLIED`.
- `UNSUPPORTED_REQUEST` is **not** a conflict type.
**Consequences.** Supersedes the outcome list in DEC-003 (`REJECTED_CONFLICT`,
`CLARIFICATION_REQUESTED` are replaced by `NOT_APPLIED` + the
`ValidationOutcome`). Conflict macro-F1 is computed over the 8 conflict types;
clarification-needed F1 and unsupported-request detection are computed over
`ValidationOutcome`. Audit A4 is superseded by this decision.

## DEC-011 — Raw → canonical → contract layering (Accepted, owner-directed) — 2026-09-20

**Decision.** The pipeline distinguishes three representations:
1. **raw semantic interpretation** (`parsing/`): open vocabulary, e.g.
   `raw_action = "scan"`; the interpreter may express any natural-language
   concept;
2. **canonical normalization** (`context/`, deterministic): raw → canonical
   ontology, e.g. `scan → survey`, plus reference resolution;
3. **mission-state contract**: canonical values only.
A raw concept with no canonical mapping is never silently mapped to an
arbitrary existing member; it produces `ValidationOutcome.UNSUPPORTED_REQUEST`.
**Consequences.** The turn schema (next task) carries raw fields; the
`UpdateRequest` schema carries canonical fields; the normalization table is
data (versioned, testable), not model behaviour.

## DEC-013 — Priority ties are representable in the contract (Accepted, owner-directed) — 2026-09-20

**Context.** The Q9 review made "no two active primary tasks share a rank" a
contract invariant. The owner rejected this: the NLP layer must faithfully
represent operator intent, not impose a downstream swarm-planning policy.
**Decision.** `mission-state/v1` permits equal `priority` values. The engine
applies priority changes literally and never re-ranks on its own. Tie
detection/handling (`priority_conflict`) is validation/policy logic.
**Consequences.** Invariant removed from the model and renumbered (I1–I8);
walkthrough turn 3 now shows the normalizer producing two explicit changes.

## DEC-012 — Architecture boundary is enforced by test (Accepted) — 2026-09-20

`tests/unit/test_architecture_boundaries.py` statically checks that
`parsing/` and `baselines/` never import `state/`, `validation/` or
`context/`, that `context/`/`validation/` never import the engine or the
interpreters, that `schema/` imports nothing above it, and that no package
other than `state/` constructs or copies a `MissionState`. The rule "no
LLM-generated output may directly mutate MissionState" is therefore checked
mechanically, not by convention.

## DEC-014 — A valid request with no effective change is `NO_CHANGE`, not a phantom version (Accepted, flagged for owner) — 2026-09-20

**Context.** Property testing of the engine produced a `MODIFY` that set a
field to the value it already held: `COMMITTED` with an empty diff and a
version bump — a misleading audit record.
**Decision.** Refine DEC-010: `VALID` + effective change → `COMMITTED`;
`VALID` + no effective change (`NO_OP`, or values already hold) →
`NO_CHANGE` (same state object, no version bump). `NOT_APPLIED` unchanged.
**Consequences.** Every committed version has a non-empty diff. The
evaluation's "state-transition accuracy" must treat gold `NO_CHANGE` for
restated values as correct.

## DEC-015 — Engine owns structural applicability; validator owns semantic conflicts (Accepted) — 2026-09-20

**Decision.** The engine refuses (as `INVALID_REQUEST` + typed `Conflict`)
anything that would break the contract or the lifecycle rules: unknown ids,
duplicate ids, modifying/removing non-active objects, overriding non-constraints.
Semantic rules (avoid-zone vs. enter, temporal overlap, priority ties,
capability mismatch, dependency cycles across tasks) are a `Validator`
injected into `apply()`; `state/` never imports `validation/`. Resolution-stage
conflicts (e.g. `reference_conflict` for ambiguous antecedents) travel on
`UpdateRequest.conflicts` and are forwarded unchanged.
**Consequences.** `validation/` (next task) implements the `Validator`
protocol over `(before, request, candidate)`.

## DEC-016 — OVERRIDE targets are constraints only, in v1 (Accepted, open for extension) — 2026-09-20

**Decision.** `override_ids` must resolve to *active constraints*. Superseding
a task is expressed as `REMOVE` + `ADD` (or `MODIFY`), not `OVERRIDE`, because
`TaskStatus` has no `overridden` member and adding one is a contract change.
**Open.** If dataset scenarios need "override the earlier instruction" for
tasks, add `TaskStatus.superseded` additively and extend the engine.

## DEC-017 — Validator interface lives in validation/; engine takes a structural callable (Accepted, owner-directed) — 2026-09-20

**Decision.** `schema/` holds data only (`Conflict`, `ValidationResult`).
`validation/protocol.py` defines `Validator` (Protocol) and
`validation/validator.py` the `RuleValidator`. `state/engine.py` types its
injected validator as `ValidatorFn = Callable[[MissionState, UpdateRequest,
MissionState], ValidationResult]`, so `state/` has no import of
`validation/` (now an enforced boundary rule). `validation/` may import
`state/diff` (a pure function) but never `state/engine`.

## DEC-018 — Touched-only conflict reporting (Accepted) — 2026-09-20

**Context.** Rules evaluate the whole candidate state. Without a filter, a
violation already present in `before` would block every later, unrelated turn.
**Decision.** A rule reports a conflict only if at least one of its subjects
was created/changed/removed/overridden by the current request
(`RuleContext.touched`, derived from the engine diff + `override_ids` +
`remove_ids`).
**Consequences.** Validation is "incremental": each turn is judged for what it
introduces. Whole-state audits (e.g. dataset validation replay) can run the
rules with `touched = all ids` if needed.

## DEC-019 — ADD may carry changes to existing objects (Accepted) — 2026-09-20

**Context.** "Actually, prioritize Zone C" creates a task *and* demotes another
(spec scenario family 16, A12). The Task-1 payload rules forbade changes in
`ADD`, making compound updates unrepresentable in one turn.
**Decision.** `ADD` = at least one addition; changes may ride along; removals
and overrides may not. `MODIFY` = changes only (no creations). Operation label
rule for the dataset: *ADD iff the turn creates a primary object*.
**Owner note (2026-09-20).** This is the *current* representation of compound
updates, adopted because of the existing A12 acceptance scenario. It must
**not** be silently expanded further. **Design point to revisit** during
context/dataset design: whether compound turns should instead be a first-class
multi-operation request, and how they are labelled for operation macro-F1.

## DEC-020 — Default priority policy is TOP_ONLY (Accepted, configurable) — 2026-09-20

**Decision.** `ValidationConfig.priority_policy` ∈ {STRICT, TOP_ONLY,
ALLOW_TIES}; default `TOP_ONLY`: only the best rank in use among active
primary tasks must be unique. Rationale: "top priority" language is what
operators most often make explicit; lower-rank ties are common and harmless.
The dataset generator must record the policy used for gold.

## DEC-021 — Capability requirements via `parameters.requires_capability` (Accepted, provisional) — 2026-09-20

**Decision.** Until a scenario needs a typed field, a task's required
capabilities are a comma-separated string in the primitive extension point;
`capability_rule` reads it. Adding a typed `required_capabilities` tuple to
`Task` later is an additive contract change.

## DEC-022 — Symbolic validation is not physical flight feasibility (Accepted, owner-directed) — 2026-09-20

**Decision.** Every rule in `validation/` operates on **mission semantics and
the symbolic relations available in the NLP phase** (named entities,
recorded `inside`/`north_of`/... relations, stated windows, stated
assignments). A `VALID` verdict means "consistent with the stated mission",
never "physically flyable"; a conflict means "contradicts the stated mission",
never "physically impossible". Geometry, kinematics, airspace, weather,
energy and real allocation are later-phase concerns (ADR-0002). In particular
`avoid_zone` and the spatial rules cannot detect a route that *geometrically*
crosses an avoided zone unless the mission states the relation symbolically.

## DEC-023 — Re-affirmed boundaries before Task 3 (Accepted, owner-directed) — 2026-09-20

1. Priority ties remain representable in `MissionState`; priority policy is
   validation configuration (DEC-013, DEC-020), never a contract invariant.
2. `Intent` stays provisional until the dataset task (DEC-008 Q1).
3. Resource allocation is outside the NLP phase; `Resource.assigned_task_ids`
   is operator-stated assignment only (DEC-009 R7); no `ResourceChange`.
4. Auxiliary-id historical reuse stays a documented open item, not redesigned.

## DEC-024 — Grounding conventions of the context layer (Accepted, revisable) — 2026-09-20

The twelve conventions A1–A12 in `docs/CONTEXT.md` §4 (mission-day clock
offsets for bare clock times; enter/go to → traverse; "keep X as backup"
creates a backup traverse only for routes; "prioritize X" inherits the
dominant action; rank-word table and dense re-ranking; backup clears
priority; single-window replacement; "again" = replay; deterministic new
entity ids; salience rules; reference-kind heuristics; operation derived from
grounded content). Each is a documented convention the dataset generator must
follow so gold and system agree; each may be revised with a DECISIONS entry.

## DEC-025 — The canonical operation is derived from grounded content (Accepted) — 2026-09-20

**Decision.** `ContextResolver` treats the parser's `operation` as a hint and
derives the request operation from what was actually grounded: OVERRIDE if any
constraint is overridden; else ADD if anything is created; else REMOVE if only
removals; else MODIFY if changes/attachments; else NO_OP.
**Consequences.** Operation macro-F1 for the *proposed system* measures the
whole interpret+ground pipeline; the parser-level operation can be reported
separately as an intermediate metric.

## DEC-026 — Never guess: ambiguity and unknowns are surfaced, with a pending slot (Accepted) — 2026-09-20

**Decision.** Reference resolution returns exactly one id or raises. Ambiguity
→ `NEEDS_CLARIFICATION` + `reference_conflict` listing the candidates + a
`PendingClarification` in the session; the next turn is first read as an
answer (unique candidate by description/place/id), otherwise the slot is
cleared. Unknown raw concepts (action, restriction, role, temporal, priority,
entity kind) → `UNSUPPORTED_REQUEST` naming the raw concept. Missing
information ("what should be done at X?") → `NEEDS_CLARIFICATION` without a
conflict.

## DEC-027 — Entity reference and entity declaration are separate (Accepted, owner-directed) — 2026-09-20

**Decision.** Reference resolution never creates an entity. `RawMention.declared`
(set by the interpreter) marks explicit introduction ("add a new waypoint
called Alpha"; the rule grammar also treats unknown bare proper names as
declarations). Resolver: one candidate → resolved; several → `NEEDS_CLARIFICATION`
+ `reference_conflict` listing them; none and not declared → `NEEDS_CLARIFICATION`
+ empty `reference_conflict`; none and declared → new entity with deterministic id.
`EntityRegistry.candidates/find` never create; `EntityRegistry.declare` does.
Mention words match entities by phrase or by distinguishing-word subset
("the north tower" ↔ "North Tower A"/"North Tower B" → ambiguous); single-letter
designators match only with their kind word ("a" never matches "Zone A").

## DEC-028 — No dominant-action inference for "Prioritize X" (Accepted, owner-directed) — 2026-09-20

**Decision.** "Prioritize Zone C" with no task on Zone C → `NEEDS_CLARIFICATION`
("What should be done at Zone C?"). The action must be independently grounded.
**Rejected/experimental alternative (recorded, not production):** inherit the
mission's dominant action (best-ranked active primary task's action) at rank 1.
It was implemented in Task 3 and removed here; it may be revisited as an
ablation of "inference vs. clarification" in the evaluation.

## DEC-029 — "Do that again" stays unresolved (Accepted, owner-directed) — 2026-09-20

**Decision.** Repetition semantics are undefined in the contract (second pass?
repeat count? re-issue of the last request?). The resolver returns
`NEEDS_CLARIFICATION` and never invents semantics to make the example pass.
Documented as a context/research limitation (`docs/CONTEXT.md` §5).

## DEC-030 — Parsing interface and provider abstraction (Accepted) — 2026-09-20

**Decision.** `SemanticInterpreter.interpret(text, turn_id, InterpretationContext)
-> TurnSemantic` is the only parser contract. `InterpretationContext` (schema/)
carries surface knowledge only (names, recent utterances, pending question).
Model-backed interpreters are `StructuredOutputInterpreter(provider)` over a
`StructuredProvider` (`complete(StructuredPrompt) -> str`); the adapter owns
JSON parsing, `TurnSemantic` validation and retry-once with repair feedback.
No concrete provider is coupled (DEC-008 Q8). `parsing/` may import only
`schema/`; `context/` never imports `parsing/` (boundary-tested). Mock and
rule interpreters exist for pipeline verification and as the B0 candidate;
they are not tuned to gold labels.

## DEC-031 — Salience never resolves non-anaphoric expressions (Accepted) — 2026-09-20

**Context.** Found while testing DEC-027: an unrelated utterance used as a
clarification "answer" resolved to the most salient entity.
**Decision.** In `resolve_reference`, an expression with content words that
describe no known entity/action/role is `Unresolved`; salience and unique-pool
fallbacks apply only to anaphors ("it", "that one", "the other one", ...).

## DEC-032 — Dataset schema `mission-dialogue/v1`: gold is pipeline-derived, layers separated (Accepted) — 2026-09-20

**Decision.** A dialogue record stores every state version once and a
`DatasetExample` per turn with three separated layers: `GoldSemantics`
(gold raw `TurnSemantic` built from the structured step, gold canonical
`UpdateRequest`, verdict, conflicts, transition, diff, state refs, typed-value
entities/references/priority/temporal/constraints/relations), `Realization`
(utterance, template id, pools, seed) and `Annotations` (categories,
difficulty, hard sets, step type). `PolicyConfig` and `DatasetManifest`
(seed, generator version, template-registry hash, lexicon hash) make every
example reproducible. Gold is produced only by the production
resolver/engine/validator (DEC-005); `validate()` replays it as a hard check.

## DEC-033 — Family-stratified dialogue-level split and leakage controls (Accepted) — 2026-09-20

**Decision.** Split = fixed 6/2/2 pattern over the *round* (`index //
n_families`), independent of content and seed; entity designator pools are
disjoint between train and dev/test; templates and lexicon have `core` and
`held_out` pools with `held_out` used only in test; per-turn `ood_lexical` /
`ood_pattern` labels reflect what the turn actually used; duplicates are keyed
by utterance + canonical request + context state; leakage is reported only
for held-out test utterances whose entity-masked shape appears in train
(in-distribution overlap of core-pattern test turns is reported separately).

## DEC-034 — Templates must cover every filled semantic slot (Accepted) — 2026-09-20

**Context.** The pilot caught templates that rendered empty slots or dropped
a stated priority.
**Decision.** A template is eligible only if its required slots are filled
and every filled semantic slot is rendered; raw gold words follow the template
when it uses a short form ("put it first").

## DEC-035 — The rule interpreter is not tuned to the dataset (Accepted, owner safeguard) — 2026-09-20

**Decision.** Text replay through `RuleBasedInterpreter` is a diagnostic in
`validate()`; its agreement (49 % on the pilot) documents B0's ceiling and is
never a pass/fail criterion. Grammar gaps found by the pilot are recorded in
`docs/DATASET_PILOT_REPORT.md`, not closed.

## DEC-036 — Resource grounding: operator-stated assignment only (Accepted) — 2026-09-20

**Decision.** `RawItem.resource` (+ `extra.capabilities`, `extra.kind`,
`reference`/`target` for the task) creates a `Resource` with a deterministic
id `U-<SLUG>` and the stated assignment; re-assignment is unsupported (no
`ResourceChange`, DEC-023). Required by the dataset's resource category.

## DEC-037 — Gold is defined by the structured step; the resolver is measured, never trusted (Accepted, owner-directed) — 2026-09-20

**Context.** Pilot v1 produced gold `UpdateRequest`s by running the gold raw
turn through `ContextResolver`, so the resolver would later be evaluated
against labels it had itself produced.
**Decision.** Each `Step` emits `gold_request(state)` from its canonical
fields using only `schema/` helpers and the dataset conventions in
`dataset/gold.py` (dense re-ranking, temporal phrase↔window table,
distinguishing-word ids, in-dialogue aliases, last-mentioned anaphora). The
engine + validator execute the gold request (execution only). `validate()`
keeps three chains apart: B gold execution (hard), C resolver agreement
(measurement, request equality modulo clarification wording and
engine-assigned auxiliary ids), D text replay (B0 diagnostic). `dataset/`
never imports `context/` on the gold path (tested).
**Consequences.** Dataset schema `mission-dialogue/v2`, generator 0.2; pilot
v1 frozen at `data/frozen/pilot_v1/`. The separation surfaced three scenario
defects and one vacuous category (aliases) that the coupled design had hidden.

## DEC-038 — Near-duplicate policy (Accepted, owner-directed) — 2026-09-20

Exact duplicate (utterance + canonical request + context state) → invalid.
Realization leakage (held-out test shape seen in train) → leakage, must be 0.
Acceptable semantic overlap (core-pattern test shape seen in train) → allowed
and reported. Documented in `docs/DATASET.md` §7.

## DEC-039 — Hard-set minimums and weighted scaling schedule (Accepted; scaling not executed) — 2026-09-20

`scaling.HARD_SET_MINIMUMS` are explicit test-turn minimums per hard set;
`SCALING_WEIGHTS` / `SCALING_ROUNDS` define the planned schedule (990
dialogues, 594/198/198); `plan()` estimates coverage from measured pilot
yields and is unit-tested against the minimums. Large-scale generation still
awaits the owner's decision.

## DEC-040 — Split mechanism stated exactly (Accepted, owner-directed) — 2026-09-20

family = `schedule[i mod S]`, round = `i // S`, split =
`SPLIT_PATTERN[round mod 10]` with pattern (TRAIN, TEST, TRAIN, DEV, TRAIN,
TRAIN, TEST, TRAIN, DEV, TRAIN). Pilot (4 rounds) = 2/1/1 per family =
22/11/11; "6/2/2" is the per-family proportion only at 10 rounds.

## DEC-041 — Aliases must be introduced in the dialogue (Accepted) — 2026-09-20

An alias is grounded only if the utterance that declares the entity states
it ("Zone A (also known as sector alpha)"); `RawMention.aliases` carries it
and `EntityRegistry.declare` records it. Pre-seeded aliases would be
unobservable knowledge and would make the alias category untestable.

## DEC-042 — Compound turns: primary operation + atomic operation set (Accepted; resolves DEC-019) — 2026-09-22

**Context.** DEC-019 left compound turns ("add X and make it top priority")
as ADD + accompanying changes with a single derived `operation` label.
**Decision.** One turn = one `UpdateRequest` = one transition (DEC-025 rule
for the primary `operation`). `GoldSemantics.operations` adds the ordered
atomic operation set computed by `schema.update.atomic_operations(request)`
(e.g. ADD → (ADD, MODIFY) when re-ranking others; OVERRIDE → (OVERRIDE, ADD)).
Non-VALID requests carry `(operation,)`. Splitting a turn into several
requests was rejected: it would create intermediate states the operator never
asked for. **Consequences.** Contract unchanged; evaluators get a
multi-operation label; validator checks `operations` is derivable from the
request.

## DEC-043 — Dataset schema `mission-dialogue/v2` finalized (Accepted) — 2026-09-22

SCENARIO (`Scenario`: family, seed, `seed_attempt`, policy, schedule index/
round) / TURN (`Realization`) / GOLD (`GoldSemantics`, `gold_source="step"`,
`step`, `operations`) / ANNOTATION (`Annotations`) are separate blocks;
field provenance (source-of-truth / derived / realized / **no** model
prediction) is documented in `schema.py` and `FINAL_DATASET_PROTOCOL.md` §1.
Any further schema change is `mission-dialogue/v3`.

## DEC-044 — Full `TaskAction` coverage and held-out designator styles (Accepted) — 2026-09-22

Generator 0.3 covers all 10 actions (direct, contextual, held-out — unit-
tested) via `track_deliver_rtb` plus `search`/`hold` in context. Eval pools
add designator styles unseen in train ("Sector 12", "Corridor Nine", "Old
Quarry"). Coverage of the other ontologies is partial and is *reported*, not
claimed (protocol §3): task_conflict, 5 constraint kinds, 5 relations, 2
resource kinds produce no turns.

## DEC-045 — Numeric priority = literal level; ordinal = position (Accepted) — 2026-09-22

"priority 2" / "p2" sets `priority = 2` literally without re-ranking
(`PriorityDirective.literal`); "second priority" / "make it first" is
positional and re-ranks densely (G1). Needed for STRICT-policy ties
(`priority_strict` family): two literal level-2 tasks conflict under STRICT
and are allowed under `top_only`. Policy is recorded per dialogue and the
validator executes under it.

## DEC-046 — Salience: explicitly mentioned objects outrank side-effect changes (Accepted) — 2026-09-22

`SessionContext.observe()` ranks ids the turn mentioned/created/overrode/
removed above ids that changed only as a side effect (e.g. re-ranked tasks),
so "it" after "add X and make it top priority" is X, not a shifted task.
Gold convention G5 already assumed this; the resolver was aligned (a resolver
fix, not a gold change — gold is step-defined).

## DEC-047 — Human audit protocol (Accepted) — 2026-09-22

Stratified sample, fixed seed, 20 turns per (family, split) (= 900 for the
final dataset), 10 % blind self-consistency repeats, checklist Q1–Q9, any N =
finding traced through the audit chain and fixed in generator/templates,
**never by editing labels**; regenerate under a new generator version.
Acceptance: finding rate ≤ 5 % per cell, self-consistency ≥ 95 %. Code:
`dataset/human_audit.py`, `scripts/human_audit_sheet.py`.

## DEC-048 — Scaling plan recalculated: 1200 dialogues, protocol frozen (Accepted) — 2026-09-22

With 15 families the weighted schedule has S = 40; pilot-v3 yields give
minimal rounds 27, fixed `SCALING_ROUNDS = 30` → 1200 dialogues (720/240/
240). Supersedes the 990 (S = 33) figure of DEC-039. Frozen pilots:
`data/frozen/pilot_v1` (0.1), `pilot_v2_draft` (0.2), `pilot_v3` (0.3, this
protocol). `docs/FINAL_DATASET_PROTOCOL.md` is normative; the final dataset
is **not** generated until the owner directs it.

## DEC-049 — Protocol rev. 2: family terminology, audit math, task_conflict family (Accepted, owner-directed) — 2026-09-22

**Terminology.** "Family" = scenario family only (16). Schedule slot (S = 42),
step type (18) and audit cell (family × split = 48) are distinct terms
(protocol §0). **Audit math.** `audit_sample_size = |families| × |splits| ×
20 = 960` (not S × 3 × 20 = 2520); weights change cell supply, not cell
count; `audit_cell_shortfalls(plan)` must be empty (unit-tested; smallest
final cell ≈ 30 turns). **task_conflict.** New family `task_duplication`
uses `duplicate_task_rule` semantics as they exist: direct re-add of an
active task, contextual retarget onto an identical active task, VALID
backup-role contrast, held-out realizations; no rule was added or changed.
All 8 `ConflictType` values are now generated and reported per split.
**Hard-set reporting.** Validation reports membership counts, unique test
turns in ≥ 1 hard set, and the full co-membership matrix. **Versions.**
Generator 0.4; pilot v4 frozen (`data/frozen/pilot_v4`, 64/376, 0 hard
issues); scaling 30 × 42 = 1260 (756/252/252), minimal rounds 27.
Supersedes the 1200 figure in DEC-048.

## DEC-050 — First-turn saturation: disjoint pool expansion + capacity guard; duplicate policy preserved (Accepted, owner-directed Option 2) — 2026-09-22

**Problem.** The first 1260-dialogue run (seed 20260922, generator 0.4)
failed the exact-duplicate hard check: 161 duplicates, 117 at turn 1, all
within train/dev (none cross-split, none in test), all in dialogues whose
5 re-seed attempts were exhausted and then appended silently.
**Evidence.** Turn 1 is realized on the empty state, so its distinct
realizations = action words × designators × priority/temporal forms ×
templates; with 10 train zones / 4 routes / 8 structures the 0.4 pools gave
e.g. `track_deliver_rtb` 32 < 36 supply and `declaration_and_alias` 16 < 18
(certain duplicates), and — because duplicates are detected across *all*
dialogues — the plain-AddTask families shared one 400-slot space against
270 train dialogues. Rebuilt analytically in `dataset/capacity.py` and
confirmed empirically (`DATASET_CAPACITY.md`).
**Correction (Option 2).** Three fully disjoint designator pools (train /
dev / test; 24 zones, 10 routes, 16 structures, 8 waypoints, 4–5 moving
targets each) mixing the same styles in every split; pairwise entity-overlap
check; entity masking in the near-duplicate shape check now covers every pool
designator. Plus the guard: `capacity_report()` (analytic + empirical, shared
spaces, FAIL/WARN, expected exhaustions), `generate()` strict
(`CapacityError`, `GenerationStats`, `MAX_ATTEMPTS = 8`),
`scripts/generate_dataset.py` refuses a run the guard rejects.
**Why the duplicate policy was preserved.** Allowing within-split turn-1
duplicates would make identical (utterance, request, state) triples count
twice in training and would hide saturation; the guard makes the problem
visible *before* generation instead.
**Expected effect / result.** Pilot v5 (seed 20260922, 64/375): 0 hard
issues, 0 re-seeds, all checks pass. Final schedule: FAIL cells 2 → 0, but
the "AddTask + top priority" shared space (long_mixed, priority_strict,
reprioritization: 144 train dialogues vs 192 first turns, saturation 0.75)
and DeclareEntity (18 vs 32) remain WARN with ≈ 14.6 expected exhaustions
→ the guard still rejects the final run. Entity count is not the binding
factor there (templates × priority forms is); resolving it is Option 3, a
separate owner decision. Generator 0.5, protocol rev. 3, pilot_v4 frozen and
untouched, `final_v1_candidate` remains non-frozen.

## DEC-051 — First-turn allocation without replacement + template diversity (Accepted, owner-directed Option 3) — 2026-09-22

**Problem.** After DEC-050 the "AddTask + top priority" shared space (144 train
dialogues / 192 first turns) and DeclareEntity (18 / 32) still made re-seed
exhaustion likely (≈ 14.6 expected); random draws with retries cannot
guarantee uniqueness when supply is a large fraction of the space.
**Decision.** (1) Every free choice of turn 1 goes through `_Live.pick`; the
allocator (`dataset/allocation.py`) explores the first step's radix, builds
the complete candidate space per pool = (shared space, split, held flags),
shuffles it with `Random(f"{master_seed}:{pool}")` and issues candidates
without replacement, realizing each to reject digit vectors that render as an
already-used exact-duplicate key. Shared spaces = `capacity.shared_groups`,
radix verified identical across the group. Re-seeds remain only for
later-turn duplicates; exhaustion of a pool or of re-seeds raises
`CapacityError`. Grants are traced (`allocation_trace.json`); reproducibility
replays the allocation. (2) Legitimate template diversity: AddTask-priority
core 2 → 6 (+2 held-out), DeclareEntity core 2 → 6 (+1 held-out), all
rendering verb/noun + target + priority form (or kind + name); the
never-eligible `add.compound.1` ("Add {target} and make it …", no verb) was
repaired. (3) `_spatial` / `_spatial_contradiction` draw their second entity
after turn 1 so it is not part of the first-turn space; the default verb is
one flat pick over (slot, word) pairs so the space is a product. (4) Headroom
policy: FAIL available < required, WARN ratio < 2, PASS otherwise —
duplicates are impossible above 1×; the 2× keeps half of every space unused
for later-turn re-seeds and for first turns to remain a sample.
**Not changed.** Schema, contract, conflict taxonomy, split math, gold
protocol, duplicate policy, hard sets, audit protocol → protocol stays rev. 3;
generator 0.6 is an implementation update.
**Result.** Pilot v6 (seed 20260922, 64/378): 0 hard issues, 0 re-seeds,
resolver 378/378, all checks pass. Final-schedule dry run (1260, exact
enumeration of 56 pools, 109 026 candidates): 0 FAIL / 0 WARN, first-turn
duplicates 0, smallest headroom ratio 3.6. Final generation is cleared
algorithmically; it has NOT been run.

## DEC-052 — OOD labels must be grounded in the rendered utterance (Accepted, owner-directed) — 2026-09-22

**Problem.** The first final run under generator 0.6 (1260 dialogues, seed
20260922) passed every hard check except the frozen leakage policy: 2
realization leaks. Root cause: `turn_used_held_lex` was set when a held-out
word was *drawn*, before template selection. A template that prints the task
noun instead of the verb ("Next up, X needs an inspection.") therefore produced
a turn labelled `ood_lexical` / `lexicon_pool=held_out` whose surface contains
no held-out material — and whose entity-masked shape also occurs in train, i.e.
a false novelty label. 46 such turns in that candidate; pilot v6 has 1. A
second defect in the same template produced "a inspection".
**Decision.** (1) Label order is template selection → consumed slots → render →
inspect the rendered string (`world.rendered_held_words`, matching the held-out-
only inventory with word boundaries, longest first) → assign `ood_lexical` /
`lexicon_pool`. The drawn candidate is never consulted. (2) Hard validator
invariants (`ood_grounding`): `ood_lexical` ⇔ `lexicon_pool == held_out` ⇔ a
held-out-only item occurs in the utterance; `ood_pattern` ⇔ the template is
held-out; every utterance matches its template's pattern signature
(`realization.matches_pattern`); recorded pool = registry pool. (3) Articles
before a variable slot come from `realization.with_article` (initial-sound
rule, incl. long "u" and silent "h"), used by `{a_noun}` / `{a_kind}`; no
hardcoded spelling. Regression tests cover all three.
**Not changed.** Contract, schema, split math, hard sets, duplicate and leakage
policy, gold protocol, ontology, scenario semantics → protocol stays rev. 3;
generator 0.7 is an implementation/labelling correctness fix.
**Result.** Pilot v7 (seed 20260922, 64/378): 0 hard issues; `ood_lexical` 27,
grounded 27, false positives 0, realization leaks 0; `ood_pattern` 36, all
grounded; reproducibility 64/64. Final-schedule dry run unchanged (56/56 pools
PASS, 0 first-turn duplicates). Pilots v4–v6 stay frozen; the two rejected
final candidates stay outside `data/frozen/`.

---

## To-do (not decisions yet)

- Verify every citation in `spec/11_RESEARCH_REFERENCES.md` before any write-up
  (audit B11).
- Write the OVERRIDE decision table (Q3) and intent taxonomy (Q1) before the
  dataset generator.
- Implement the provider abstraction per DEC-008 Q8 (parsing task).
- Repetition semantics for "do that again" (DEC-029: unresolved by design).
- Concrete local/hosted `StructuredProvider` adapters (model stage).
- Close ontology gaps in the generator (stay_within/altitude/
  speed/keep_distance/max_duration, east/west/adjacent/contains/near,
  sensor/payload) — protocol §3/§13; each bumps the generator version.
- Final generation per protocol §12 (owner call; cleared by the DEC-051 dry run).
- Whether `declared` should be decided by the parser (surface) or by context
  (meaning) for learned interpreters — dataset stage.
- Id reuse for deleted windows/dependencies (`TW-n`, `D-n`): unique within a
  state, not across history (they are physically deleted). If cross-history
  uniqueness is required, keep deleted auxiliaries with a status or add an id
  counter to metadata (contract change). Decide before the dataset generator.
- Resource assignment changes ("send UAV-2 to Zone A") have no `ResourceChange`
  yet; only creation via `new_resources`. Add when a scenario needs it.
