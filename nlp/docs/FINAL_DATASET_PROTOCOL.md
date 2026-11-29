# Final dataset protocol — `mission-dialogue/v2`, generator 0.7 (rev. 3, 2026-09-22 — CLEARED, see §14/§15)

> Generators 0.6 and 0.7 are **implementation updates under rev. 3**: no protocol
> semantics changed (schema, contract, conflict taxonomy, split math, gold protocol,
> duplicate policy, leakage policy, hard sets, audit protocol are identical). 0.6:
> first turns allocated without replacement (DEC-051), 11 templates added / 1 repaired,
> two builders draw their later-turn entity after turn 1. 0.7: OOD-lexical labels are
> grounded in the rendered utterance and articles agree with the following word
> (DEC-052).

This document freezes the protocol under which the final Phase-1 dataset will
be generated. It is normative: any deviation requires a new generator version,
a DECISIONS entry, and a re-validated pilot. Nothing in this document has been
used to generate the final dataset yet (STOP condition of Task 5c).

Executable counterparts (all under `src/missionstate/dataset/`):
`schema.py` (§1), `steps.py`/`gold.py` (§2), `generator.py` (§3, §5),
`realization.py`/`world.py` (§6), `validate.py` (§7, §8), `human_audit.py`
(§9), `scaling.py` (§10), `capacity.py` + `allocation.py` (§14). Reports for the
frozen pilot v7 (`data/frozen/pilot_v7/`, 64 dialogues / 378 turns, master seed
20260922, template hash `0b76cf635aa84af9`, lexicon hash `07ea4a624ef2bffb`): `DATASET_PILOT_VALIDATION.md`, `DATASET_PILOT_AUDIT.md`,
`DATASET_SCALING_PLAN.md`, `DATASET_CAPACITY.md` (theoretical),
`DATASET_ALLOCATION_DRY_RUN.md` (operative guard, final schedule),
`data/frozen/pilot_v7/human_audit_sheet.md`, `data/frozen/pilot_v7/allocation_trace.json`.

## 0. Terminology: four things that are not "family"

| term | definition | count | where |
|---|---|---|---|
| **scenario family** | a named dialogue-construction script (`FAMILY_BUILDERS[name]`), recorded as `Scenario.scenario_family`. The only thing the word *family* means in this protocol. | **16** | `generator.FAMILIES` |
| **schedule slot** | one position in the generation schedule; a family with weight k occupies k slots per round. Slot count S = Σ weights. Slots decide *how many* dialogues of a family exist per round, nothing else. | S = 16 (uniform, pilot) / **42** (weighted, final) | `scaling.weighted_schedule()` |
| **step type** | the structured-intent class of one turn (`AddTask`, `Retarget`, `Override`, …), recorded as `Annotations.step_type`; templates are keyed by it. | 18 | `steps.py`, `realization.py` |
| **audit cell** | (scenario family, split). Audit sampling is stratified by cell, never by slot or step type. | 16 × 3 = **48** | `human_audit.sample_for_audit` |

Hard sets and categories are per-turn labels orthogonal to all four.

---

## 1. Final dataset schema (DEC-043)

Version string `mission-dialogue/v2`. One `DialogueRecord` per dialogue; the
JSONL file holds records, the manifest holds generation metadata.

```
DialogueRecord
├─ dataset_version, dialogue_id, split
├─ scenario: Scenario                         SCENARIO block (source of truth)
│    scenario_id, scenario_family, initial_state_version,
│    generation_seed, seed_attempt, policy: PolicyConfig,
│    schedule_index, schedule_round
├─ states: [MissionState v0..vn]              stored once, referenced by version
└─ turns: [DatasetExample]
     ├─ example_id, dialogue_id, turn_id, split (+ scenario_id, generation_seed, policy accessors)
     ├─ gold: GoldSemantics                   GOLD block
     │    gold_source = "step" (literal), step (human-readable structured intent),
     │    intent, operation, operations[], turn_semantic (gold RAW), request (gold CANONICAL),
     │    entities, references, priority, temporal, constraints, relations,
     │    resolution, conflicts, conflict_types, transition, clarification,
     │    unsupported_concepts, state_before_version, state_after_version, diff
     ├─ realization: Realization              TURN block
     │    utterance, template_id, form, template_pool, lexicon_pool, realization_seed
     └─ annotations: Annotations              ANNOTATION block
          categories[], difficulty, hard_sets[] (test only), step_type
```

Field provenance (documented in the `schema.py` module docstring):

| Provenance | Fields |
|---|---|
| SOURCE OF TRUTH (chosen by the structured step) | `scenario.*`, `gold.step`, `gold.intent`, `gold.operation`, `gold.turn_semantic`, `gold.request`, `gold.entities`, `gold.references`, `gold.priority`, `gold.temporal`, `gold.constraints`, `gold.relations` |
| DERIVED (deterministic engine/validator execution of the gold request; pure functions of source-of-truth fields) | `gold.operations` (= `atomic_operations(request)`), `gold.resolution`, `gold.conflicts`, `gold.conflict_types`, `gold.transition`, `gold.clarification`, `gold.unsupported_concepts`, `gold.diff`, `states[k>0]`, `state_*_version`, `annotations.*` (from step type + realization pools + split) |
| REALIZED (template + lexicon draw from the recorded seed) | `realization.*` |
| MODEL PREDICTION | **none** — no field of the dataset is produced by a model or by `ContextResolver` |

`DatasetManifest`: `dataset_version, generator_version, master_seed, policy,
schedule[], dialogues, turns, split_counts, template_registry_hash,
lexicon_hash, notes`. The validator refuses a manifest whose hashes or
generator version differ from the code that validates it.

## 2. Gold independence and compound representation

**Gold is defined by the step** (DEC-037). Every step type in `steps.py`
implements `gold_request(state, turn_id)` using only `schema/` helpers and the
conventions G1–G6 in `gold.py`. The engine + validator *execute* the request
(chain B, hard); `ContextResolver` is measured against it (chain C) and never
imported by `generator.py`/`steps.py`/`gold.py` (import-tested).

**Compound turns (DEC-042, resolves DEC-019).** A turn keeps ONE primary
`operation` (the operation of its gold `UpdateRequest`, per DEC-025) and gains
`operations`, the ordered tuple of atomic operations the request performs,
computed by `schema.update.atomic_operations()`:

| request | `operation` | `operations` |
|---|---|---|
| "Add X and make it the top priority" | ADD | (ADD, MODIFY) — re-ranking others |
| "Patrol A, then patrol B" (two tasks) | ADD | (ADD,) — one ADD, two objects |
| "Override that restriction; enter Zone C" | OVERRIDE | (OVERRIDE, ADD) |
| clarification / unsupported / no-op | CLARIFY / NO_OP / … | (op,) |

Rationale: the contract's request model is already multi-object; splitting a
turn into several requests would create intermediate states the operator
never asked for and would break "one turn = one transition". `operations`
gives evaluators the multi-operation label without changing the contract.

## 3. Ontology coverage (DEC-044) — contract unchanged

| ontology | contract | covered in pilot v4 | how / gap |
|---|---|---|---|
| `TaskAction` | 10 | **10/10** | survey/inspect/patrol/monitor/search/hold/traverse across families; track/deliver/return_to_base in `track_deliver_rtb`. Every action has a direct add, a contextual later-turn reference (modify/remove) and a held-out realization (unit-tested, `test_all_ten_actions_are_covered`). |
| `ConflictType` | 8 | **8/8** | constraint, temporal (dependency-order vs window; no-fly window), priority (STRICT ties), spatial (contradictory relations), dependency (cycle), resource, reference, and **task_conflict** via `task_duplication` (rev. 2): direct (re-adding an active task: same action/target/role), contextual ("move the Zone H survey to Zone F" onto an identical active task), a VALID contrast (same action/target **as backup** — different role, per `duplicate_task_rule`), held-out realizations in test. Reported per split by the validator. |
| `ConstraintKind` | 7 | 2/7 | avoid_zone, no_fly_window (`stay_within` is wired but no family emits it). Gap: stay_within, altitude_limit, speed_limit, keep_distance, max_duration. |
| `SpatialRelationKind` | 8 | 3/8 | inside, north_of, south_of (incl. contradictory pairs). Gap: east/west/adjacent/contains/near. |
| `ResourceKind` | 3 | 1/3 | uav. Gap: sensor, payload. |

Actions and conflict types are fully covered (contract unchanged). The
remaining constraint/relation/resource gaps produce no dataset turns; they are
listed as a remaining risk (§13) and can be closed by adding steps without
changing the schema or the split protocol (each addition bumps the generator
version).

Designator pools (rev. 3, DEC-050): **three fully disjoint pools** (train /
dev / test), each 24 zones + 10 routes + 16 structures + 8 waypoints + 4–5
moving targets + 4 UAVs + 1 base + 4–5 aliases. Every pool mixes the same
designator *styles* — letter zones ("Zone A"), numbered sectors ("Sector 12"),
named areas ("Relay Area"), colour routes, named corridors/lanes ("Cedar Lane",
"Corridor Nine"), landmark structures ("Old Quarry", "Clock Tower"), NATO
waypoints — so a style never identifies a split; unseen-ness of *names* is
total, unseen-ness of *wording* comes only from held-out templates/lexicon.
(Rev. 2 wrongly described "Sector 12 / Corridor Nine / Old Quarry" as
held-out styles in use; they were alias entries no family emitted.) Aliases
are declared in-dialogue (DEC-041). Distinguishing words are unique within a
split across kinds.

## 4. Split math (DEC-040) — verified by `scaling.split_math`

Dialogue `i` → family `schedule[i mod S]`, round `r = i // S`, split
`SPLIT_PATTERN[r mod 10]` with pattern
`(TRAIN, TEST, TRAIN, DEV, TRAIN, TRAIN, TEST, TRAIN, DEV, TRAIN)`. Every
family appears in every split; the split is a function of the round only.

| rounds | schedule | dialogues | per schedule slot | totals train/dev/test |
|---|---|---|---|---|
| 4 (pilot v7) | uniform, S=16 | 64 | 2 / 1 / 1 | **32 / 16 / 16** |
| 10 | uniform, S=16 | 160 | 6 / 2 / 2 | 96 / 32 / 32 |
| **30 (final)** | weighted, S=42 | **1260** | 18 / 6 / 6 | **756 / 252 / 252** |

The pilot is a 2/1/1 split per family, not 6/2/2. The validator checks every
record's `split` and `schedule_round` against this formula (`split_math`).

## 5. Families and weighted schedule

16 scenario families (weight = schedule slots = dialogues per round):
basic_lifecycle 1, declaration_and_alias 1, constraint_conflict_override 4,
ambiguity_clarification 5, temporal 3, reprioritization 2, dependency 2,
resource 2, spatial 2, unsupported_and_noop 5, long_mixed 4,
track_deliver_rtb 2, temporal_conflicts 3, priority_strict 2 (policy
`strict`), spatial_contradiction 2, task_duplication 2 → S = 42.

Per-dialogue `PolicyConfig` is recorded and the validator executes each
dialogue under its own recorded policy.

## 6. Realization strategy

- 114 templates over 18 step types (`registry_hash` in the manifest; 0.6 added 6 core
  + 2 held-out AddTask-priority and 4 core + 1 held-out DeclareEntity templates and
  repaired the never-eligible `add.compound.1`). Pools:
  `core` (any split) and `held_out` (TEST only). **Every step type has ≥ 3
  held-out templates** (unit-tested).
- Lexicon `world.LEXICON`: `core`/`held_out` word pools per slot; a turn is
  `ood_lexical` only if it actually used a held-out word.
- Eligibility rule: a template is used only if all its required slots are
  filled AND it renders every filled semantic slot (no silent content drop).
- Short priority forms set the gold raw priority word to the uttered form.
- OOD labels are **surface-grounded** (DEC-052): `ood_lexical` /
  `lexicon_pool="held_out"` iff a held-out-only lexical item is actually rendered
  (`world.rendered_held_words`), `ood_pattern` iff the utterance comes from a
  held-out template and matches its pattern signature (`realization.matches_pattern`).
  Both are hard checks (`ood_grounding`). Articles before a variable slot are chosen
  by `realization.with_article` (sound-based), never hardcoded.
- Aliases appear only at declaration ("Zone A (also known as sector alpha)").
- Clarification continuations: answers by description, place, id, ordinal.
- LLM paraphrase is NOT part of this protocol (future layer; never gold).

## 7. Leakage policy (chain E; `NearDuplicatePolicy`)

| class | definition | rule | check |
|---|---|---|---|
| exact duplicate | same normalized utterance + same canonical request + same context state, across dialogues | forbidden; generator re-seeds the dialogue deterministically (`seed_attempt`, DEC-038) | `duplicate` (hard) |
| near duplicate / realization leakage | TEST utterance from a held-out template or lexicon whose entity-masked *shape* (every pool designator → `ENT`) occurs in TRAIN | forbidden (novelty label would be false); must be 0 | `template_leakage`, `lexicon_leakage` (hard) |
| template leakage | held-out template id used outside TEST | forbidden | `template_disjointness` (hard) |
| lexical leakage | held-out-only word in a TRAIN utterance | forbidden | `lexical_disjointness` (hard) |
| paraphrase leakage | core-template TEST shape also in TRAIN | **acceptable by design** (seen-pattern condition); counted and reported as "acceptable semantic overlap", never labelled unseen | `acceptable_overlap` (measurement) |
| entity leakage | any designator (name, alias, base, moving target) shared between two splits | forbidden; three disjoint pools (`TRAIN_POOLS`, `DEV_POOLS`, `TEST_POOLS`), checked pairwise | `entity_overlap` (hard) |
| dialogue leakage | turns of one dialogue in two splits | forbidden; split is per dialogue | `split_integrity` (hard) |
| state leakage | identical (state, request) pair across splits | covered by the exact-duplicate key (context state is part of it); a TEST turn may share a request *type* with TRAIN | `duplicate` |
| seed leakage | two dialogues with the same `generation_seed` | forbidden | `seed_leakage` (hard) |

## 8. Validator checks (all executed by `validate(records, manifest)`)

Hard (any issue fails the dataset): schema round trip; seed uniqueness;
state-version chain; split math (split/round = f(index)); reproducibility
(every dialogue regenerated from its recorded seed/attempt/policy and compared
whole); `gold_source == "step"`; split integrity; template/lexicon leakage;
template/lexical disjointness; conflict-label consistency; category
consistency; hard-set labels = f(categories) and test-only; reference
integrity; exact duplicates; gold execution (request → engine+validator
reproduces stored verdict, conflicts, diff, state); manifest hashes/version/
counts; entity overlap.
Measurement (reported, not failing): resolver agreement (chain C), acceptable
overlap, hard-set membership vs unique turns, co-membership pairs, family ×
split counts, categories by split.
Diagnostic: rule-interpreter text replay (B0 baseline; never tuned to gold).

## 9. Human audit protocol (DEC-047; `human_audit.py`, `scripts/human_audit_sheet.py`)

1. **Sampling**: stratified by **audit cell = (scenario family, split)**,
   fixed seed, `AUDIT_TURNS_PER_CELL = 20`. Executable:
   `scaling.audit_sample_size(FAMILIES) = |families| × |splits| × 20 =
   16 × 3 × 20 = **960 turns`** for the final dataset. The schedule length
   S = 42 is *not* a family count: a family with weight k contributes k
   dialogues per round to the **same** cell, so weights change cell *supply*
   (`plan.estimated_cell_turns`), not the number of cells. Supply check:
   `audit_cell_shortfalls(plan)` must be empty — with 30 rounds the smallest
   cell (weight-1 families, dev/test: 6 dialogues) supplies ≈ 30 turns ≥ 20
   (unit-tested; re-checked on real records by `cells_below_minimum`). Cells
   smaller than 20 are taken whole and reported as short — the pilot has 47
   such cells; the final dataset must have none.
2. **Self-consistency**: 10 % of the sample (ceil → 96 turns) is re-presented
   blind in a shuffled order (`R…` ids); reviewer agreement with their own
   first pass is recorded per question.
3. **Checklist** Q1–Q9 (intent match, referent identifiability, operation +
   atomic set, verdict, conflict completeness, clarification candidates,
   diff correctness, label justification, naturalness). Y / N / NA per
   question; any N = finding.
4. **Disagreement handling**: a finding is traced through the audit chain
   (`DATASET_PILOT_AUDIT.md` format: step → gold request → expected diff →
   utterance → resolver → replayed state). Root cause is fixed in the
   **generator/templates/lexicon/steps, never in a label**; the dataset is
   regenerated under a new generator version and re-validated. Hand-edited
   labels are forbidden.
5. **Reporting**: per-family, per-split finding rates and self-consistency
   rates are published with the dataset; no aggregate hides a weak cell.
6. **Acceptance**: every cell has finding rate ≤ 5 % after fixes, and self-
   consistency ≥ 95 %; otherwise iterate.

## 10. Scaling plan (executable: `scripts/plan_scaling.py` → `DATASET_SCALING_PLAN.md`)

Hard-set minimums (TEST turns): coreference_ambiguity 60, unsupported 60,
compound 80, long_context 80, temporal 80, contradiction 100, priority 100,
clarification_continuation 60, unseen_lexical 150, unseen_pattern 150.

From pilot v5's measured per-dialogue yields, the weighted schedule (S = 42)
needs **27 rounds minimum**; the plan fixes **30 rounds = 1260 dialogues
(756 / 252 / 252)**, estimated 7 890 turns, ~1 434 unique test turns in ≥ 1
hard set (pilot v6 yields). History: 990 (S = 33) → 1200 (S = 40) → 1260 (S = 42).

**Hard-set reporting (mandatory in every validation report):** (A) membership
count per hard set, (B) unique test turns in ≥ 1 hard set, and (C) the full
symmetric co-membership matrix (diagonal = A). Pilot v7: 94 test turns, 78
unique, 122 memberships (matrix in `DATASET_PILOT_VALIDATION.md`). Minimums apply to (A); (B) and (C) make the overlap visible.

## 11. Research-integrity rules

- No model output is ever a label. Gold = step; engine executes; resolver and
  interpreters are measured.
- Versions: schema `mission-dialogue/v2`, generator `dataset-generator/0.3`,
  template registry and lexicon hashes are in every manifest; any change to
  templates, lexicon, steps, families, schedule or policy bumps the generator
  version and re-runs the pilot + validation.
- Frozen artifacts are never regenerated in place: `data/frozen/pilot_v1`
  (0.1), `pilot_v2_draft` (0.2), `pilot_v3` (0.3, rev. 1), `pilot_v4` (0.4, rev. 2),
  `pilot_v5` (0.5), `pilot_v6` (0.6, allocation), `pilot_v7` (0.7, OOD grounding).
  A frozen pilot validates only against its own generator version. The two rejected
  final candidates live outside `frozen/`: `data/processed/final_v1_candidate` (0.4,
  161 duplicates) and `final_v1_candidate_gen06` (0.6, 2 realization leaks). `data/processed/final_v1_candidate` (0.4, 161 duplicates)
  is NOT frozen and must never be used.
- Rule interpreter B0 stays untuned; its text-replay rate is a baseline, not
  a dataset quality metric.
- Every published number is per family / per split / per hard set; no
  composite score.
- Reproduction: `generate_dataset.py --seed <master> --dialogues N` +
  `validate_dataset.py` must reproduce every record byte-for-byte
  (checked by the reproducibility check).

## 12. Command to generate the final dataset (NOT yet executed; cleared by §14, awaiting owner)

```
uv run python scripts/generate_dataset.py --seed <master_seed> --dialogues 1260 \
    --schedule weighted --out data/processed/final_v1
uv run python scripts/validate_dataset.py --data data/processed/final_v1 --report docs/DATASET_FINAL_VALIDATION.md
uv run python scripts/human_audit_sheet.py --data data/processed/final_v1 --out data/processed/final_v1/human_audit_sheet.md
```

(`--schedule weighted` selects `scaling.weighted_schedule()`; the manifest
records the schedule.)

## 14. First-turn capacity: allocation without replacement (DEC-050/051) — CLEARED

**Problem (DEC-050).** Turn 1 is realized on the empty state, so families with an
indistinguishable first step share one first-turn space; random draws with
re-seeding exhaust their retry budget once the scheduled supply is a sizeable
fraction of that space (first 1260 run: 161 duplicates).

**Mechanism (DEC-051, `allocation.py`).** Every free choice of the first turn goes
through `_Live.pick(key, options)`. An `ExploreOracle` records the choice keys
and option counts (the radix) of a family's first step; the candidate space is
the mixed-radix product; for each **pool** = (shared space, split, held-out
flags) the allocator shuffles `range(N)` with `Random(f"{master_seed}:{pool}")`
and issues candidates in that order, **without replacement**. Each candidate is
realized (single-turn build) and its exact-duplicate key checked against every
key already used, so digit vectors that render identically are skipped (on-the-
fly de-duplication). Shared spaces come from `capacity.shared_groups` and the
radix is verified identical for every family of a group. Re-seeds remain only
for later-turn exact duplicates (none in pilot v6) and `generate()` raises
`CapacityError` rather than ever emitting a duplicate; a pool that runs dry also
raises. The chosen pool / ordinal / signature of every attempt is written to
`allocation_trace.json`. Reproducibility replays the allocation over all earlier
dialogues and attempts (`FirstTurnAllocator.replay`), then rebuilds from the seed.

**Headroom policy.** Duplicates are impossible while available ≥ required, so
headroom is not a collision margin; it (1) absorbs later-turn re-seeds (each burns
one candidate) and (2) keeps first turns a *sample* of the space rather than the
whole grid. Verdicts per pool: **FAIL** available < required; **WARN** headroom
ratio < 2 (less than half the space unused); **PASS** otherwise.

**Result for the final schedule** (`DATASET_ALLOCATION_DRY_RUN.md`, seed
20260922, 1260 dialogues, exact post-dedup enumeration of all 56 pools): 0 FAIL,
0 WARN, 56 PASS; first-turn duplicates under allocation **0**; smallest headroom
ratio 3.6 (plain-AddTask shared space, train: 270 required / 960 available),
then DeclareEntity train 5.3 (18 / 96), track train 5.6 (36 / 200), the former
binding "top priority" space 12.8 (144 / 1848 post-dedup). Total available
109 026 first turns for 1 260 required.

Theoretical (analytic) capacity per family/split remains in
`DATASET_CAPACITY.md`; its WARNs reflect the old random-draw model and are
informational only.

## 15. OOD surface grounding (DEC-052)

The first 0.6 final run failed the leakage policy with 2 realization leaks: a
held-out verb was *drawn* for a template that prints the task noun ("Next up, X
needs an inspection."), so the turn was labelled `ood_lexical` although no
held-out word surfaced, and its entity-masked shape also occurs in train (46
such mislabelled turns in that candidate; pilot v6 carries 1). The label order
is now: template selection → consumed slots → render → inspect the rendered
string against the held-out-only inventory → assign OOD metadata. Validator
invariants (hard, `ood_grounding`): `ood_lexical` ⇔ `lexicon_pool == held_out`
⇔ at least one held-out-only item occurs in the utterance; `ood_pattern` ⇔ the
template is held-out; every utterance matches its template's signature; the
recorded pool equals the registry pool. Pilot v7: 27 `ood_lexical` turns, 27
grounded, 0 false positives, 0 realization leaks.

## 13. Remaining risks

- Ontology gaps in §3 (5 constraint kinds, 5 relations, 2 resource kinds) — evaluation over those classes would have no examples.
- Estimates in §10 are per-dialogue means from a 60-dialogue pilot; the final
  dataset's actual hard-set counts are verified by the validator after
  generation, and rounds are increased if a minimum is missed.
- Realization is template-bound; naturalness (Q9) is what the human audit is
  for. LLM paraphrase remains outside this protocol.
- The human audit has not been performed yet; the pilot sheet exists for
  dry-running the procedure only (47 short cells).
- Held-out *templates* remain labelled by pool (a held-out pattern is a pattern
  whether or not its slot fillers are unusual); only lexical novelty needed surface
  grounding.
- Later-turn exact duplicates are handled by re-seeding (strict); the dry run
  cannot see them without building dialogues. Pilot v6 had 0; the final run's
  generator output reports the count.

