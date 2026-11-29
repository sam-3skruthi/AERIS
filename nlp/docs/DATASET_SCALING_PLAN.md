# Scaling plan (executable estimate)

- rounds: 30; schedule length: 42; dialogues: **1260**
- split (exact, dialogue-level): {'train': 756, 'test': 252, 'dev': 252}
- estimated turns by split: {'dev': 1578.0, 'test': 1578.0, 'train': 4734.0} (total 7890)
- estimated unique test turns in >=1 hard set: 1350.0
- minimums met: **yes** 

## Family distribution (exact dialogues)

| family | train | dev | test |
|---|---|---|---|
| ambiguity_clarification | 90 | 30 | 30 |
| basic_lifecycle | 18 | 6 | 6 |
| constraint_conflict_override | 72 | 24 | 24 |
| declaration_and_alias | 18 | 6 | 6 |
| dependency | 36 | 12 | 12 |
| long_mixed | 72 | 24 | 24 |
| priority_strict | 36 | 12 | 12 |
| reprioritization | 36 | 12 | 12 |
| resource | 36 | 12 | 12 |
| spatial | 36 | 12 | 12 |
| spatial_contradiction | 36 | 12 | 12 |
| task_duplication | 36 | 12 | 12 |
| temporal | 54 | 18 | 18 |
| temporal_conflicts | 54 | 18 | 18 |
| track_deliver_rtb | 36 | 12 | 12 |
| unsupported_and_noop | 90 | 30 | 30 |

## Hard sets: estimated test memberships vs minimums

| hard set | minimum | estimate |
|---|---|---|
| hard_coreference_ambiguity | 60 | 60.0 |
| hard_unsupported | 60 | 60.0 |
| hard_compound | 80 | 132.0 |
| hard_long_context | 80 | 120.0 |
| hard_temporal | 80 | 162.0 |
| hard_contradiction | 100 | 180.0 |
| hard_priority | 100 | 294.0 |
| hard_clarification_continuation | 60 | 60.0 |
| hard_unseen_lexical | 150 | 546.0 |
| hard_unseen_pattern | 150 | 516.0 |

## Human-audit math (DEC-047)

- audit cells = scenario families x splits = 16 x 3 (schedule length S = 42 is NOT the family count)
- planned audit turns = 16 x 3 x 20 = **960**; self-consistency repeats = 96 (10 %)
- estimated turns per smallest cell: 30.0; cells below 20: none

## Categories (estimated turns, all splits)

- alias: 30.0
- ambiguity: 300.0
- clarification_continuation: 300.0
- clarify: 600.0
- compound: 660.0
- conflicting_constraint: 900.0
- constraint: 330.0
- coreference: 1560.0
- dependency: 210.0
- entity_declaration: 90.0
- long_dialogue: 600.0
- modify: 1440.0
- no_op: 420.0
- ood_lexical: 682.5
- ood_pattern: 645.0
- override: 240.0
- priority_update: 1470.0
- remove: 390.0
- resource: 120.0
- simple_add: 3390.0
- spatial_reference: 450.0
- temporal_reference: 810.0
- unsupported: 300.0

Dialogue counts and splits are exact; turn, category and hard-set numbers are estimates from the pilot's measured per-dialogue yields.

Minimal rounds meeting every minimum with this schedule: 27
