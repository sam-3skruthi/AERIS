# Dataset design — `mission-dialogue/v2`, generator 0.7

> Normative protocol: `docs/FINAL_DATASET_PROTOCOL.md` (frozen 2026-09-22). This
> file is the design rationale; where the two differ, the protocol wins.

Code: `src/missionstate/dataset/` — `schema.py`, `world.py` (name pools +
lexicon), `steps.py` (structured semantic steps), `realization.py`
(templates), `generator.py` (families; gold executed by the engine),
`validate.py`, `scaling.py`, `capacity.py`, `allocation.py`, `audit.py`,
`human_audit.py`, `io.py`. CLI: `scripts/generate_dataset.py`,
`validate_dataset.py`, `plan_scaling.py`, `capacity_report.py`,
`dry_run_allocation.py`, `audit_dataset.py`, `human_audit_sheet.py`.

## 1. Research principle and the three chains (DEC-037)

**Source of truth = the structured scenario step.** Every step fixes the
operator's intent in canonical terms (entity ids, task ids, action, rank,
window, constraint kind, ...) and emits its own gold `UpdateRequest`
(`steps.py`, using only `schema/` helpers and the dataset conventions in
`gold.py`). The deterministic engine + validator then *execute* that request
to obtain the expected state. `ContextResolver` is **never** consulted to
produce gold.

```
GOLD GENERATION (independent)
  structured step ──gold_request()──► gold canonical UpdateRequest
                                        │  state.apply + RuleValidator  (execution only)
                                        ▼
                                  expected TransitionResult / diff / state

RESOLVER EVALUATION (measurement, validate() chain C)
  gold raw TurnSemantic ──ContextResolver──► predicted UpdateRequest ══? gold request
                                        │  engine + validator
                                        ▼
                                  replayed state ══? expected state

TEXT REPLAY (diagnostic B0, validate() chain D)
  realized utterance ──RuleBasedInterpreter──► ContextResolver ──► engine ──► validator
                                                                     ▼
                                                        replayed state ══? expected state
```

Request equality is *modulo* non-semantic fields: clarification wording and
the auxiliary ids the engine assigns itself (`temporal_id`, `dependency_id`).
Pilot v7 (frozen, 378 turns): gold execution 378/378 (hard), resolver
agreement 378/378 (measurement), text replay 108/378 (B0 baseline).

Conventions the gold relies on are stated in `gold.py` and are dataset
conventions, not resolver behaviour: G1 dense re-ranking (insert at rank,
renumber 1..n), G2 the temporal phrase ↔ window table, G3 distinguishing words
= name minus kind keywords (`schema/ids.entity_id`), G4 aliases exist only if
the dialogue introduces them at declaration ("Zone A (also known as sector
alpha)"), G5 "it"/"that one" refer to the most recently *mentioned* task
(DEC-024 A10) - the scenario chooses referents accordingly.

## 2. Schema (`schema.py`, DEC-032, finalized DEC-043)

`DialogueRecord{dataset_version, dialogue_id, split, scenario: Scenario,
states[0..n], turns[]}` — `Scenario{scenario_id, scenario_family,
initial_state_version, generation_seed, seed_attempt, policy, schedule_index,
schedule_round}` is the SCENARIO block; states are stored **once** and
referenced by version. Field provenance (source-of-truth / derived / realized /
model-prediction = none) is in the protocol §1 and the module docstring.

`DatasetExample` = `example_id, scenario_id, dialogue_id, turn_id, split,
generation_seed, policy` + three separated layers (v2 adds
`GoldSemantics.gold_source = "step"` and `GoldSemantics.step`, the
human-readable structured intent used by the audit chain):

| Layer | Model | Fields |
|---|---|---|
| scenario semantics | `GoldSemantics` | `gold_source`, `step`, `intent`, `operation`, `operations` (atomic set, DEC-042), `turn_semantic` (gold **raw**), `request` (gold **canonical**), `entities` (typed-value mentions), `references` (expression → id / candidates), `priority` (task → rank), `temporal`, `constraints`, `relations`, `resolution`, `conflicts`, `conflict_types`, `transition`, `clarification`, `unsupported_concepts`, `state_before_version`, `state_after_version`, `diff` |
| realization | `Realization` | `utterance`, `template_id`, `form`, `template_pool`, `lexicon_pool`, `realization_seed` |
| evaluation annotations | `Annotations` | `categories`, `difficulty`, `hard_sets`, `step_type` |

`PolicyConfig` records everything gold depended on (priority policy, resolver/
engine/validator versions, replay interpreter). `DatasetManifest` records the
generator version, master seed, counts, template-registry hash and lexicon hash.

## 3. Scenario generation (`generator.py`)

- `dialogue_seed(master, index, attempt)` = SHA-256 → every dialogue has its
  own recorded seed; `random.Random(seed)` is the only randomness from turn 2
  on. **Turn 1 is allocated without replacement** (DEC-051): a seeded
  permutation of the complete first-turn candidate space of the dialogue's
  shared space / split / held-out flags, de-duplicated on the fly; the grant is
  logged in `allocation_trace.json`. `attempt` > 0 only when a later-turn
  exact duplicate forced a deterministic re-seed (DEC-038); it is recorded in
  `Scenario.seed_attempt`.
- **Family** = `schedule[index mod len(schedule)]`; **round** = `index //
  len(schedule)`. The split is a function of the round only (§7).
- Steps are chosen **against the expected state** (the generator executes each
  gold request before choosing the next step): conflicts, ambiguities, cycles
  and capability gaps are constructed intentionally.
- Sixteen scenario families (v0.3 adds `track_deliver_rtb`, `temporal_conflicts`,
  `priority_strict` (STRICT policy, literal priority levels, DEC-045),
  `spatial_contradiction`; v0.4 adds `task_duplication` for `task_conflict`).
  Terminology (scenario family ≠ schedule slot ≠ step type ≠ audit cell) is
  fixed in the protocol §0; `ambiguity_clarification` and
  `unsupported_and_noop` emit two instances of their scarce hard-set turns.

## 4. Ontology: contract vs. generator coverage (DEC-044)

The **`mission-state/v1` contract** is unchanged. Generator 0.3 exercises all
**10/10 `TaskAction`** values (direct, contextual and held-out per action,
unit-tested) and **8/8 conflict types** (v0.4). Constraint kinds 2/7, spatial relations
3/8, resource kinds 1/3 — see the protocol §3 for the exact gap list; these
are remaining risks, not claims.

## 5. Realization strategy (`realization.py`)

- 114 templates over 18 step types; forms: direct, conversational, elliptical,
  reference, compound, temporal, override. Every step type has ≥ 3 held-out
  templates (unit-tested).
- A template is eligible only if its required slots are filled **and** it
  renders every filled semantic slot (no silent content drop — a bug the pilot
  caught and fixed).
- When a template uses a short priority form ("put it first"), the gold raw
  priority word is set to the uttered form so raw gold and text agree.
- `core` templates: any split. `held_out` templates: **test only** (unseen
  wording pattern). Lexicon likewise has `core` / `held_out` pools; a turn is
  labelled `ood_lexical` only if a held-out-only item is **rendered in the
  utterance** (DEC-052, hard check `ood_grounding`), not merely drawn.

## 6. Category taxonomy

simple_add, entity_declaration, modify, remove, override, no_op, clarify,
coreference, alias, spatial_reference, temporal_reference, priority_update,
constraint, conflicting_constraint, dependency, resource, ambiguity,
unsupported, compound, long_dialogue, ood_lexical, ood_pattern. A turn may
carry several; failures are never collapsed into one bucket. Difficulty
easy/medium/hard is derived from categories. Hard sets (test only):
coreference_ambiguity, long_context, unseen_lexical, unseen_pattern, compound,
contradiction, temporal, priority, unsupported, clarification_continuation.
Hard-set labels are a pure function of categories (validator check).

## 7. Split mechanism (owner point 2) and leakage prevention (DEC-033, DEC-038)

**Exact mechanism.** Dialogue `i` belongs to family `schedule[i mod S]` and
round `r = i // S` (S = schedule length; 16 for the uniform pilot schedule).
`SPLIT_PATTERN = (TRAIN, TEST, TRAIN, DEV, TRAIN, TRAIN, TEST, TRAIN, DEV,
TRAIN)` is indexed by `r mod 10`. Therefore:

| rounds | schedule | dialogues | per schedule slot | totals |
|---|---|---|---|---|
| 4 (pilot v7) | uniform, S=16 | 64 | **2 train / 1 dev / 1 test** | 32 / 16 / 16 |
| 10 | uniform, S=16 | 160 | 6 / 2 / 2 | 96 / 32 / 32 |
| 30 (final, `--schedule weighted`, S=42) | weighted | 1260 | 18 / 6 / 6 | 756 / 252 / 252 |

The pilot is **not** a 6/2/2 split; 6/2/2 is the per-family proportion that
the pattern yields at 10 rounds. `scaling.split_math()` computes the exact
counts and is unit-tested.

**Near-duplicate policy** (`NearDuplicatePolicy`):

| Class | Definition | Verdict |
|---|---|---|
| exact duplicate | same normalized utterance + same canonical request + same context state | invalid (hard check) |
| realization leakage | a TEST utterance from a **held-out** template or lexicon whose entity-masked shape also occurs in TRAIN | leakage (its novelty label would be false); must be 0 |
| acceptable semantic overlap | a TEST utterance from **core** templates/lexicon sharing a shape with TRAIN | acceptable: the seen-pattern condition by design; gold structure still differs |

Other controls: dialogue-level split; three pairwise-disjoint designator pools
(train / dev / test, DEC-050); held-out templates/lexicon test-only, labelled
per turn; unique recorded seeds; first turns allocated without replacement
(`allocation.py`, dry run `docs/DATASET_ALLOCATION_DRY_RUN.md`); strict
generation (`CapacityError` instead of a silent duplicate).

## 7b. Hard-set minimums and scaling plan (DEC-039, recalculated)

`scaling.HARD_SET_MINIMUMS` (test memberships): coreference_ambiguity 60,
unsupported 60, compound 80, long_context 80, temporal 80, contradiction 100,
priority 100, clarification_continuation 60, unseen_lexical 150,
unseen_pattern 150. `SCALING_WEIGHTS` give S = 42 (protocol §5). From pilot
v7's measured yields, `minimal_rounds` = 27; `SCALING_ROUNDS = 30` → **1260
dialogues (756/252/252)**, est. 7 890 turns, est. 1 350 unique hard test
turns (990 → 1200 → 1260 as families were added). Human-audit math:
`audit_sample_size()` = 16 families × 3 splits × 20 = 960 turns;
`audit_cell_shortfalls(plan)` is empty.
Report: `docs/DATASET_SCALING_PLAN.md`. The plan is unit-tested; it is a
plan, not a dataset.

## 8. Known limitations of this design

- Realization is template-based; naturalness is bounded by the template set.
  LLM paraphrase (behind the same provider interface, never as gold source) is
  the planned next realization layer, with human audit.
- The rule interpreter's text-replay agreement (29 % on pilot v7) is a
  baseline property, not a dataset property; see the pilot report.
- Compound turns: primary `operation` + atomic `operations` (DEC-042).
- "Do that again" is not generated (DEC-029).
- First-turn capacity (DEC-050/051): resolved by allocation without
  replacement; the final-schedule dry run passes with smallest headroom
  ratio 3.6 (protocol §14).
