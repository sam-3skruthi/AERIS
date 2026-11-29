# Dataset pilot — human-review report (2026-09-20)

> **Pilot v1 is frozen** at `data/frozen/pilot_v1/` (generator 0.1, schema v1) as the audit
> artifact this report was written against. The protocol corrections below produced
> **pilot v2** (generator 0.2, frozen as `data/frozen/pilot_v2_draft/`, 253 turns) — see §7 —
> and the protocol freeze produced **pilot v3** (generator 0.3, `data/frozen/pilot_v3/`,
> 60 dialogues / 355 turns) — see §8 — then **pilot v4** (generator 0.4, `data/frozen/pilot_v4/`,
> 64 dialogues / 376 turns, `task_duplication` family) — see §9 — then **pilot v5**
> (generator 0.5, `data/frozen/pilot_v5/`, expanded disjoint pools + capacity guard) — see §10 — then **pilot v6** (generator 0.6,
> `data/frozen/pilot_v6/`, first-turn allocation without replacement) — see §11 — then **pilot v7** (generator 0.7,
> `data/frozen/pilot_v7/`, OOD surface grounding) — see §12.

Pilot: `uv run python scripts/generate_dataset.py --seed 20260920 --dialogues 44 --out data/processed/pilot`
(data is git-ignored; fully reproducible from the seed). Automatic report:
`docs/DATASET_PILOT_VALIDATION.md`. Design: `docs/DATASET.md`.

## 1. Pilot statistics

| | |
|---|---|
| dialogues / turns | 44 / 237 (train 22/118, dev 11/59, test 11/60) |
| families | 11, four dialogues each, every family in every split |
| dialogue length | 4–6 turns (long_mixed: 12) |
| difficulty | easy 81, medium 57, hard 99 |
| forms | conversational 94, direct 83, elliptical 18, reference 16, compound 12, temporal 9, override 5 |
| outcomes | VALID/COMMITTED 191, VALID/NO_CHANGE 12, INVALID 24, NEEDS_CLARIFICATION 6, UNSUPPORTED 4 |
| hard sets (test) | unseen_lexical 36, unseen_pattern 23, priority 10, contradiction 5, temporal 4, long_context 4, compound 3, coreference_ambiguity 2, unsupported 1 |
| generator / templates / lexicon | `dataset-generator/0.1`, registry hash `9db2b097255a6227`, lexicon hash `4f84ae283f758f16` |

Category counts (all splits): simple_add 105, modify 48, coreference 40,
priority_update 40, ood_lexical 36, ood_pattern 23, conflicting_constraint 20,
long_dialogue 16, spatial_reference 16, temporal_reference 16, compound 12,
no_op 12, remove 12, constraint 8, clarify 8, dependency 8, entity_declaration
8, override 8, resource 8, alias 4, ambiguity 4, unsupported 4.

## 2. Automatic checks

| Check | Result |
|---|---|
| schema validity (round trip) | pass |
| gold replay (raw gold → resolver → engine → validator reproduces request, verdict, conflicts, diff, state) | **237/237** |
| state-version / reference / id integrity | pass |
| conflict-label and category consistency | pass |
| exact duplicates (utterance + request + context) | 0 |
| seed uniqueness | pass |
| held-out template / lexicon outside test | 0 |
| entity-name overlap train ↔ dev/test | none |
| held-out test shapes also present in train | 0 |
| categories with zero examples | none |
| text replay via rule interpreter (diagnostic) | 116/237 agree (49 %) |

## 3. Examples from every major category

| Category | Utterance (split) | Gold |
|---|---|---|
| simple_add | "Zone G: patrol." (train) | ADD → COMMITTED, +T-1, +Z-G |
| entity_declaration | "Add a new structure called Rail Yard." | ADD → +S-RAIL-YARD |
| modify / priority / coreference | "Make that the top priority." | MODIFY → T-2 rank 1 (others shifted explicitly) |
| spatial_reference | "On second thought, move the Zone G patrol to Zone B." | MODIFY → T-1.target = Z-B |
| remove | "Forget it, drop the Water Plant survey." | REMOVE → T-2 cancelled |
| alias | "Actually, make the red corridor the top priority." | MODIFY via alias → Route Red task |
| constraint | "Do not enter Zone C." | ADD → +C-1 avoid_zone |
| conflicting_constraint + temporal | "Please enter Zone C for 30 seconds." | INVALID_REQUEST, constraint_conflict, state unchanged |
| override | "Override that restriction; enter Zone C for 30 seconds." | OVERRIDE → C-1 overridden, +T-2, +TW-1 (30 s) |
| compound | "Patrol Zone F, then patrol Zone E." | ADD → +T-1, +T-2 |
| ambiguity / clarify | "On second thought, move that one to Zone G." | NEEDS_CLARIFICATION, reference_conflict (T-1, T-2), question returned |
| clarify (answer) | "I mean the Zone F patrol." | pending turn completed → MODIFY committed |
| dependency | "Do the Water Plant inspection only after the Zone I inspection." | ADD → +D-1 |
| dependency (cycle) | reverse dependency in the same dialogue | INVALID_REQUEST, dependency_conflict |
| resource | "Use UAV-1 (camera and thermal) for the Zone F monitoring." | ADD → +U-UAV-1 assigned |
| resource (capability) | "Use UAV-2 (camera) for that one." (task requires thermal) | INVALID_REQUEST, resource_conflict |
| unsupported | "Refuel at Zone B." | UNSUPPORTED_REQUEST ("refuel at") |
| no_op | "Okay, keep the previous plan." | NO_OP → NO_CHANGE |
| long_dialogue (12 turns) | see `D00010` in the pilot: add, add, re-rank, constraint, backup route, retarget, no-op, blocked entry, override+entry, cancel, "the other one", hold | final state reproduced by replay |
| ood_lexical (test) | "I want you to circle Zone N." | ADD (circle → patrol) |
| ood_pattern (test) | "Two jobs: watch Zone U; patrol Zone V." | ADD → +T-1, +T-2 |

## 4. Problems detected during the pilot (and what was done)

Fixed at the source before the final pilot:

1. Compound templates rendered with an empty priority slot ("Add Zone L and make it .") → templates now require their slots.
2. Templates silently **dropped** semantic content ("Scan Zone G." for a step with `priority=top`) → a template must render every filled semantic slot.
3. Gold raw priority word disagreed with the uttered short form ("number one" vs "put it first") → raw gold follows the template.
4. Re-rank steps could restate the current rank (gold `NO_CHANGE`, intent `revise`) → rank chosen against the live state.
5. Family and split were correlated (index modulo both) → dependency/resource/spatial had no train dialogues → family-stratified split pattern.
6. `ood_lexical` was applied dialogue-wide, including to turns with no lexical slot → per-turn labelling.
7. Exact duplicate first turns from a 4-name structure pool → pools enlarged (still small; see §5).
8. Plain constraint additions were labelled `conflicting_constraint` → new `constraint` category.
9. "scan Route Blue as backup" → route tasks are `traverse`.
10. A real `context/` bug: `change_verb("keep an eye on")` matched the change verb "keep" by substring → fixed in `vocabulary.change_verb` (exact task-action phrases are never change verbs).

Still open (human review):

| Issue | Examples | Assessment |
|---|---|---|
| Slightly unnatural phrasing in held-out templates/lexicon | "Mark the amber corridor number one now.", "Also, take a look at Zone R as reserve.", "Limit that one to 30 seconds." | understandable, not nonsensical; keep but consider rewording before scaling |
| Clarification wording exposes ids | "Which task do you mean by 'that one': the patrol of Zone F [T-1] or …" | acceptable for evaluation; operator-facing wording is a later concern |
| Small hard sets | coreference_ambiguity 2, unsupported 1, compound 3 in test | pilot scale only; scaling must raise per-hard-set counts to ≥ 50 |
| Category imbalance | simple_add 105 vs alias/ambiguity/unsupported 4 | inherent in family design; add families or weights (§6) |
| Contradiction coverage | only avoid-zone, capability, dependency-cycle, containment conflicts | no temporal-overlap, no_fly_window, priority-tie (policy) conflicts generated yet |
| Rule-interpreter text replay 49 % | see breakdown below | a **baseline** result, not a dataset defect; NOT to be fixed by tuning B0 |
| No `resource`/`dependency` text-replay agreement | 0/8 each | the grammar has no rule for these forms — expected, documents B0's ceiling |

Text-replay disagreement breakdown (diagnostic): 40 → UNSUPPORTED (grammar
labels multi-word or descriptive phrases as unknown verbs), 35 parser errors
(elliptical "X: verb", "make the other one …", interjections with a comma such
as "Also, …"), 31 → NEEDS_CLARIFICATION (bare proper names treated as
references by the grammar in some positions), 14 wrong-but-valid commits, 1
false conflict. Per category the grammar agrees on no_op 12/12, unsupported
4/4, override 7/8, constraint 7/8, temporal 12/16, but coreference 15/40,
priority 12/40, dependency 0/8, resource 0/8.

## 5. Leakage risks

- Entity pools are disjoint by construction, but the **kind words** (zone,
  route, tower, …) and **designator style** ("Zone X") are shared — a model can
  learn the pattern; that is intended (it is the generalisation we test), but
  "Zone K" vs "Zone A" is a weak novelty signal. Recommend a third designator
  style in test (e.g. "Sector 7", "the old quarry").
- Core templates are shared across splits: the *seen-pattern* test condition
  is deliberately in-distribution (4 shape overlaps reported), the *held-out*
  condition has 0 overlaps.
- Aliases are fixed per pool; test aliases never appear in train.

## 6. Weaknesses in the generation protocol / recommended changes before scaling

1. **Realization diversity**: 50 templates is thin; add ≥ 3 held-out templates
   per step type and a second lexical held-out layer; then an LLM paraphrase
   pass behind the provider interface with human audit (never as gold).
2. **Family weights**: scale families non-uniformly (ambiguity, unsupported,
   alias, compound ×3) so every hard set reaches ≥ 50 test turns.
3. **More conflict types**: temporal overlap, no-fly windows, priority ties
   under STRICT policy (policy recorded per dataset), contradictory spatial
   relations.
4. **Clarification continuation variants**: answers by id, by place, by
   description, and a "moved on" follow-up; currently one answer form.
5. **Compound representation** (DEC-019): decide before scaling whether
   compound turns remain ADD+changes or become multi-operation; the label
   `operation` for compounds is currently the derived one.
6. **Human audit protocol** (audit B9): sample ≥ 20 per family per split,
   one annotator + self-consistency re-annotation of 10 %, record
   agreement; fix templates, not labels.
7. **Rule interpreter**: leave as is (B0). Document its grammar gaps as
   findings; do not close them to raise agreement.
8. **Unsupported concepts**: a held-out unsupported lexicon exists (evacuate,
   paint, …); add unsupported *restrictions* and *temporal* phrases too.


## 7. Protocol corrections (pilot v2, generator 0.2)

| Owner point | Correction |
|---|---|
| 1 ontology count | Documented: contract 10 actions, pilot exercises 7 (`DATASET.md` §4). Contract unchanged. |
| 2 split math | Documented exactly: family = index mod S, round = index // S, `SPLIT_PATTERN[round mod 10]`; pilot = 2/1/1 per family (22/11/11); 6/2/2 only at 10 rounds. Unit-tested (`split_math`). |
| 3 gold independence | Every step emits its own gold `UpdateRequest` (`steps.py`, `gold.py`); the engine executes it; `ContextResolver` is never in the gold path (import-tested). `validate()` separates chain B (gold execution, hard) from chain C (resolver agreement, measurement) and chain D (text replay, diagnostic). |
| 4 hard-set coverage | `scaling.py`: explicit minimums per hard set, weighted schedule, plan estimator from measured yields; scarce families emit ×2. Plan meets all minimums at 990 dialogues. |
| 5 near-duplicates | `NearDuplicatePolicy` distinguishes exact duplicate / realization leakage / acceptable semantic overlap; reported separately. |
| 6 pilot quality | v1 frozen; version incremented (schema v2, generator 0.2). |
| 7 audit chain | `scripts/audit_dataset.py` → `docs/DATASET_PILOT_AUDIT.md`: step → gold request → expected diff → realization → resolver output → replayed state → equality, per turn. |

**What the separation found** (measured against the independent gold, before
fixes): 31/237 resolver disagreements. Non-semantic: pre-assigned auxiliary ids
(now normalised in the comparison). Genuine gold/scenario defects, fixed in
the scenarios (not in the resolver): (a) `long_mixed` "the other one" intended
a task the salience convention would not pick; (b) "Keep it for 30 seconds"
intended the last-*added* task while "it" denotes the last-*mentioned* one;
(c) **aliases were never introduced in any dialogue**, so alias references
could only ever resolve when the resolver defined gold — aliases are now
declared in the utterance ("Zone A (also known as sector alpha)") and carried
on the raw mention. After the fixes: resolver agreement **253/253**, gold
execution **253/253**, text replay 92/253 (36 %, B0 baseline; unchanged
policy: not tuned).

Pilot v2 hard sets (test): coreference_ambiguity 2, clarification_continuation
2, unsupported 2, compound 4, long_context 4, temporal 4, contradiction 6,
priority 10, unseen_lexical 36, unseen_pattern 23 — still pilot-scale; the
scaling plan, not the pilot, is what meets the minimums.

## 8. Pilot v3 (generator 0.3, frozen protocol — 2026-09-22)

`uv run python scripts/generate_dataset.py --seed 20260920 --dialogues 60 --out data/frozen/pilot_v3`
(4 rounds × 15 families = 60 dialogues, **30/15/15**, 355 turns). Reports:
`DATASET_PILOT_VALIDATION.md`, `DATASET_PILOT_AUDIT.md` (8 dialogues),
`DATASET_SCALING_PLAN.md`, `data/frozen/pilot_v3/human_audit_sheet.md`
(349 items, 35 repeats; 44 cells below the 20-turn minimum — pilot scale).

| Check | Result |
|---|---|
| hard-check issues (all check families incl. reproducibility 60/60, split math, manifest hashes, hard-set = f(categories)) | **0** |
| gold execution replay (chain B) | 355/355 |
| resolver agreement with step gold (chain C, measurement) | 355/355 |
| text replay via rule interpreter (chain D, B0 diagnostic; untuned) | 103/355 (29 %) |
| realization leakage / exact duplicates / entity overlap | 0 / 0 / none |
| acceptable semantic overlap (core-pattern test shapes also in train) | 8 |
| families × splits | every family in every split (2/1/1) |
| all 10 actions direct + contextual + held-out | yes (unit-tested) |

Hard sets (test): 89 test turns, **80 unique turns** in ≥ 1 hard set, **145
memberships**: unseen_lexical 46, unseen_pattern 42, priority 20,
contradiction 10, temporal 9, compound 7, long_context 5,
clarification_continuation 2, coreference_ambiguity 2, unsupported 2.
Largest co-memberships: unseen_lexical+unseen_pattern 19,
priority+unseen_lexical 12. Minimums are on memberships; unique counts are
published alongside so the overlap is visible.

Scaling estimate from these yields: minimal rounds 27; planned 30 rounds ×
40 = **1200 dialogues (720/240/240)**, est. 7 560 turns, est. 1 410 unique
hard test turns; every minimum met (`DATASET_SCALING_PLAN.md`).

Defects found and fixed during v0.3 (fixed in generator/templates, never in
labels): `SpatialRelation` step-type name clash; rtb removal via pronoun
resolving to the wrong task; exact-duplicate first turns (deterministic
re-seed, `seed_attempt`); validator not using the dialogue's recorded policy;
"priority 3" re-ranking instead of setting a literal level (DEC-045);
salience preferring side-effect changes (DEC-046); NoOp lacking held-out
templates (3 added).

## 9. Pilot v4 (generator 0.4, protocol rev. 2 — 2026-09-22)

`uv run python scripts/generate_dataset.py --seed 20260920 --dialogues 64 --out data/frozen/pilot_v4`
(4 rounds × 16 families, **32/16/16**, 376 turns). Adds `task_duplication`
(task_conflict: direct + contextual + backup-role contrast). Hard checks 0;
gold execution 376/376; resolver agreement 376/376; text replay 123/376
(33 %, B0 untuned); realization leakage 0; acceptable overlap 13; entity
overlap none; reproducibility 64/64; **conflict types 8/8** in every split.

Hard sets (test): 94 test turns, **84 unique**, **135 memberships**; matrix in
`DATASET_PILOT_VALIDATION.md`. Scaling: minimal rounds 27; 30 × 42 = **1260
dialogues (756/252/252)**, est. 7 830 turns, 1 440 unique hard test turns.
Audit math: 16 × 3 × 20 = 960 planned audit turns; every final cell ≥ 20
(smallest ≈ 30). Pilot audit sheet: 370 items, 37 repeats, 47 short cells
(pilot scale).

## 10. Pilot v5 (generator 0.5, protocol rev. 3 — 2026-09-22)

`uv run python scripts/generate_dataset.py --seed 20260922 --dialogues 64 --out data/frozen/pilot_v5`
(4 rounds × 16 families, 32/16/16, 375 turns; **0 re-seeds**). Context: the
first 1260 run under 0.4 failed with 161 exact duplicates (DEC-050). Pilot v5
checks: hard issues 0; gold execution 375/375; resolver agreement 375/375;
text replay 112/375 (30 %, B0 untuned); realization leakage 0; acceptable
overlap 16; entity overlap none (train/dev, train/test, dev/test);
reproducibility 64/64; conflict types 8/8; hard sets (test) 93 turns / 80
unique / 125 memberships; scaling 30 × 42 = 1260, minimal rounds 27, audit
960 turns, no short cell. Capacity guard (`DATASET_CAPACITY.md`): pilot
schedule OK (0 WARN); final schedule 0 FAIL / 12 WARN, expected ≈ 14.6
exhausted re-seeds → **rejected**; see protocol §14.

## 11. Pilot v6 (generator 0.6, protocol rev. 3 implementation update — 2026-09-22)

`uv run python scripts/generate_dataset.py --seed 20260922 --dialogues 64 --out data/frozen/pilot_v6`
(4 rounds × 16 families, 32/16/16, 378 turns; **0 re-seeds, 0 first-turn
retries**; `allocation_trace.json` written). Checks: hard issues 0; gold
execution 378/378; resolver agreement 378/378; text replay 108/378 (29 %, B0
untuned); realization leakage 0; acceptable overlap 12; entity overlap none
(pairwise); reproducibility 64/64 (allocation replayed); conflict types 8/8;
10/10 actions; hard sets (test) 94 turns / 81 unique / 126 memberships; scaling
30 × 42 = 1260, minimal rounds 27, audit 960, no short cell. Final-schedule
allocation dry run (`DATASET_ALLOCATION_DRY_RUN.md`): 56 pools PASS, 0 first-
turn duplicates, smallest headroom ratio 3.6.

## 12. Pilot v7 (generator 0.7, protocol rev. 3 labelling fix — 2026-09-22)

`uv run python scripts/generate_dataset.py --seed 20260922 --dialogues 64 --out data/frozen/pilot_v7`
(4 rounds × 16 families, 32/16/16, 378 turns; 0 re-seeds; generator
`dataset-generator/0.7`, protocol rev. 3, template hash `0b76cf635aa84af9`,
lexicon hash `07ea4a624ef2bffb`). Context: the 0.6 final run failed the leakage
policy with 2 realization leaks caused by ungrounded `ood_lexical` labels
(DEC-052).

| check | result |
|---|---|
| hard issues (incl. the new `ood_grounding`) | **0** |
| gold execution / gold independence | 378/378, resolver never in the gold path |
| resolver agreement (measurement) | 378/378 |
| text replay (B0 diagnostic) | 108/378 |
| exact duplicates / template / lexical / entity / dialogue / state / seed leakage | 0 |
| realization leakage | **0** |
| reproducibility (allocation replayed) | 64/64 |
| families / actions / conflict types | 16 in every split, 10/10, 8/8 |
| hard sets (test) | 94 turns, 78 unique, 122 memberships; minimums planned at 1260 |
| OOD labels | `ood_lexical` A = 27, grounded B = 27, false positives C = 0, leaks D = 0; `ood_pattern` 36, all matching a held-out template |

For contrast, pilot v6 under the new invariants: 31 `ood_lexical` of which 4
ungrounded (8 hard issues) — it stays frozen as the artefact of generator 0.6.
Article realization: "needs an inspection" (12), "needs a survey/monitoring"
(4); no mismatched article anywhere in the pilot.
