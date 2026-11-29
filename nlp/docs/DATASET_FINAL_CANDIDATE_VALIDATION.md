# Automatic validation

- dialogues: 1260, turns: 7867
- hard-check issues: **161** {'duplicate': 161}
- gold execution replay: hard checks `gold_execution_*` (0 issues = every stored state/diff/verdict reproduced by executing the step's gold request)
- resolver agreement with step gold (measurement): request 7867/7867, state 7867/7867
- text replay via rule interpreter (diagnostic B0): 2905/7867
- realization leakage (held-out test shape seen in train): 0
- acceptable semantic overlap (core-pattern test turns sharing a shape with train): 418
- entity-name overlap train vs dev/test: none
- categories with zero examples: none

## Outcomes

- INVALID_REQUEST/NOT_APPLIED: 900
- NEEDS_CLARIFICATION/NOT_APPLIED: 300
- UNSUPPORTED_REQUEST/NOT_APPLIED: 300
- VALID/COMMITTED: 5887
- VALID/NO_CHANGE: 480

## Families by split

- dev: ambiguity_clarification=30, basic_lifecycle=6, constraint_conflict_override=24, declaration_and_alias=6, dependency=12, long_mixed=24, priority_strict=12, reprioritization=12, resource=12, spatial=12, spatial_contradiction=12, task_duplication=12, temporal=18, temporal_conflicts=18, track_deliver_rtb=12, unsupported_and_noop=30
- test: ambiguity_clarification=30, basic_lifecycle=6, constraint_conflict_override=24, declaration_and_alias=6, dependency=12, long_mixed=24, priority_strict=12, reprioritization=12, resource=12, spatial=12, spatial_contradiction=12, task_duplication=12, temporal=18, temporal_conflicts=18, track_deliver_rtb=12, unsupported_and_noop=30
- train: ambiguity_clarification=90, basic_lifecycle=18, constraint_conflict_override=72, declaration_and_alias=18, dependency=36, long_mixed=72, priority_strict=36, reprioritization=36, resource=36, spatial=36, spatial_contradiction=36, task_duplication=36, temporal=54, temporal_conflicts=54, track_deliver_rtb=36, unsupported_and_noop=90

## Hard sets (test): membership counts vs unique turns

- test turns: 1571; turns in >=1 hard set: 1389; memberships: 2522
- reproducibility: 1260 dialogues regenerated from seed
- hard_clarification_continuation: 60
- hard_compound: 132
- hard_contradiction: 180
- hard_coreference_ambiguity: 60
- hard_long_context: 120
- hard_priority: 294
- hard_temporal: 162
- hard_unseen_lexical: 727
- hard_unseen_pattern: 727
- hard_unsupported: 60

### Co-membership matrix (test turns; diagonal = membership count)

| | coreference_ambiguity | long_context | unseen_lexical | unseen_pattern | compound | contradiction | temporal | priority | unsupported | clarification_continuation |
|---|---|---|---|---|---|---|---|---|---|---|
| coreference_ambiguity | 60 | 0 | 24 | 32 | 0 | 0 | 0 | 0 | 0 | 0 |
| long_context | 0 | 120 | 75 | 39 | 0 | 0 | 0 | 48 | 0 | 0 |
| unseen_lexical | 24 | 75 | 727 | 346 | 69 | 64 | 51 | 170 | 32 | 0 |
| unseen_pattern | 32 | 39 | 346 | 727 | 73 | 96 | 100 | 41 | 28 | 32 |
| compound | 0 | 0 | 69 | 73 | 132 | 0 | 0 | 72 | 0 | 0 |
| contradiction | 0 | 0 | 64 | 96 | 0 | 180 | 60 | 12 | 0 | 0 |
| temporal | 0 | 0 | 51 | 100 | 0 | 60 | 162 | 0 | 0 | 0 |
| priority | 0 | 48 | 170 | 41 | 72 | 12 | 0 | 294 | 0 | 0 |
| unsupported | 0 | 0 | 32 | 28 | 0 | 0 | 0 | 0 | 60 | 0 |
| clarification_continuation | 0 | 0 | 0 | 32 | 0 | 0 | 0 | 0 | 0 | 60 |

## Conflict types by split (contract has 8)

- covered: 8/8; missing: none
- dev: constraint_conflict=60, dependency_conflict=24, priority_conflict=12, reference_conflict=60, resource_conflict=12, spatial_conflict=12, task_conflict=24, temporal_conflict=36
- test: constraint_conflict=60, dependency_conflict=24, priority_conflict=12, reference_conflict=60, resource_conflict=12, spatial_conflict=12, task_conflict=24, temporal_conflict=36
- train: constraint_conflict=180, dependency_conflict=72, priority_conflict=36, reference_conflict=180, resource_conflict=36, spatial_conflict=36, task_conflict=72, temporal_conflict=108

## Categories (all / by split)

- alias: 30 (dev=6, test=6, train=18)
- ambiguity: 300 (dev=60, test=60, train=180)
- clarification_continuation: 300 (dev=60, test=60, train=180)
- clarify: 600 (dev=120, test=120, train=360)
- compound: 660 (dev=132, test=132, train=396)
- conflicting_constraint: 900 (dev=180, test=180, train=540)
- constraint: 330 (dev=66, test=66, train=198)
- coreference: 1560 (dev=312, test=312, train=936)
- dependency: 210 (dev=42, test=42, train=126)
- entity_declaration: 90 (dev=18, test=18, train=54)
- long_dialogue: 600 (dev=120, test=120, train=360)
- modify: 1440 (dev=288, test=288, train=864)
- no_op: 420 (dev=84, test=84, train=252)
- ood_lexical: 727 (dev=0, test=727, train=0)
- ood_pattern: 727 (dev=0, test=727, train=0)
- override: 240 (dev=48, test=48, train=144)
- priority_update: 1470 (dev=294, test=294, train=882)
- remove: 390 (dev=78, test=78, train=234)
- resource: 120 (dev=24, test=24, train=72)
- simple_add: 3367 (dev=676, test=671, train=2020)
- spatial_reference: 450 (dev=90, test=90, train=270)
- temporal_reference: 810 (dev=162, test=162, train=486)
- unsupported: 300 (dev=60, test=60, train=180)

## Templates

- add.compound.2: 319
- add.conv.1: 388
- add.conv.2: 421
- add.direct.1: 492
- add.direct.2: 521
- add.ellip.1: 368
- add.held.1: 49
- add.held.2: 59
- add.held.3: 84
- add.held.4: 77
- add.held.compound: 20
- add.held.compound2: 21
- add.temporal.1: 38
- ans.1: 126
- ans.2: 142
- ans.held.1: 16
- ans.held.2: 6
- ans.held.3: 10
- con.conv.1: 140
- con.direct.1: 125
- con.global.1: 37
- con.global.2: 41
- con.held.1: 9
- con.held.2: 14
- con.held.3: 12
- con.held.global: 6
- con.held.global2: 6
- decl.conv.1: 35
- decl.direct.1: 42
- decl.held.1: 6
- decl.held.2: 4
- decl.held.3: 3
- deliver.conv.1: 22
- deliver.direct.1: 32
- deliver.held.2: 3
- deliver.held.3: 3
- dep.conv.1: 95
- dep.direct.1: 87
- dep.held.1: 6
- dep.held.2: 12
- dep.held.3: 10
- move.conv.1: 224
- move.direct.1: 234
- move.held.2: 52
- noop.1: 379
- noop.held.1: 13
- noop.held.2: 13
- noop.held.3: 15
- ovr.compound.1: 86
- ovr.conv.1: 87
- ovr.direct.1: 41
- ovr.held.1: 15
- ovr.held.2: 8
- ovr.held.3: 3
- prio.conv.1: 374
- prio.direct.1: 362
- prio.ref.1: 374
- rel.direct.1: 161
- rel.held.1: 7
- rel.held.2: 6
- rel.held.3: 6
- res.conv.1: 55
- res.direct.1: 57
- res.held.1: 4
- res.held.2: 1
- res.held.3: 3
- rm.conv.1: 169
- rm.direct.1: 182
- rm.held.1: 11
- rm.held.2: 10
- rm.held.3: 18
- rtb.conv.1: 26
- rtb.direct.1: 28
- rtb.held.1: 2
- rtb.held.2: 1
- rtb.held.3: 3
- track.conv.1: 32
- track.direct.1: 22
- track.held.1: 3
- track.held.2: 1
- track.held.3: 2
- two.conv.1: 144
- two.direct.1: 124
- two.held.1: 12
- two.held.2: 9
- two.held.3: 11
- unsup.1: 272
- unsup.held.1: 5
- unsup.held.2: 12
- unsup.held.3: 11
- win.conv.1: 111
- win.direct.1: 125
- win.held.1: 13
- win.held.2: 10
- win.held.3: 11

## Issues

- [duplicate] D00393.t01: duplicate of D00030.t01
- [duplicate] D00456.t01: duplicate of D00415.t01
- [duplicate] D00531.t01: duplicate of D00434.t01
- [duplicate] D00533.t01: duplicate of D00197.t01
- [duplicate] D00534.t01: duplicate of D00196.t01
- [duplicate] D00535.t01: duplicate of D00410.t01
- [duplicate] D00541.t01: duplicate of D00113.t01
- [duplicate] D00612.t03: duplicate of D00234.t03
- [duplicate] D00620.t01: duplicate of D00452.t01
- [duplicate] D00620.t04: duplicate of D00325.t04
- [duplicate] D00620.t06: duplicate of D00325.t06
- [duplicate] D00625.t01: duplicate of D00029.t01
- [duplicate] D00645.t01: duplicate of D00534.t01
- [duplicate] D00653.t01: duplicate of D00002.t01
- [duplicate] D00656.t02: duplicate of D00026.t02
- [duplicate] D00656.t03: duplicate of D00110.t03
- [duplicate] D00660.t01: duplicate of D00618.t01
- [duplicate] D00661.t01: duplicate of D00409.t01
- [duplicate] D00661.t03: duplicate of D00535.t03
- [duplicate] D00661.t04: duplicate of D00535.t04
- [duplicate] D00661.t05: duplicate of D00535.t05
- [duplicate] D00666.t01: duplicate of D00659.t01
- [duplicate] D00667.t01: duplicate of D00448.t01
- [duplicate] D00668.t01: duplicate of D00087.t01
- [duplicate] D00714.t01: duplicate of D00122.t01
- [duplicate] D00729.t01: duplicate of D00015.t01
- [duplicate] D00737.t01: duplicate of D00647.t01
- [duplicate] D00737.t02: duplicate of D00401.t02
- [duplicate] D00737.t03: duplicate of D00401.t03
- [duplicate] D00738.t01: duplicate of D00210.t01
- [duplicate] D00742.t01: duplicate of D00111.t01
- [duplicate] D00746.t01: duplicate of D00535.t01
- [duplicate] D00750.t01: duplicate of D00435.t01
- [duplicate] D00793.t01: duplicate of D00771.t01
- [duplicate] D00812.t01: duplicate of D00624.t01
- [duplicate] D00813.t01: duplicate of D00644.t01
- [duplicate] D00823.t01: duplicate of D00184.t01
- [duplicate] D00823.t03: duplicate of D00610.t03
- [duplicate] D00826.t01: duplicate of D00813.t01
- [duplicate] D00827.t01: duplicate of D00405.t01
- [duplicate] D00828.t01: duplicate of D00238.t01
- [duplicate] D00835.t01: duplicate of D00743.t01
- [duplicate] D00854.t01: duplicate of D00645.t01
- [duplicate] D00855.t01: duplicate of D00532.t01
- [duplicate] D00862.t01: duplicate of D00378.t01
- [duplicate] D00864.t01: duplicate of D00230.t01
- [duplicate] D00864.t02: duplicate of D00528.t02
- [duplicate] D00864.t03: duplicate of D00528.t03
- [duplicate] D00865.t01: duplicate of D00632.t01
- [duplicate] D00867.t01: duplicate of D00114.t01

## Text-replay disagreements (diagnostic)

- D00000.t01 [parser] 'Zone F: search.': no grammar rule matches 'Zone F: search'
- D00000.t02 [state] 'Survey Old Mill.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00000.t03 [state] 'Make that the highest priority now.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00000.t04 [state] 'On second thought, move the Zone F search to Zone I.': INVALID_REQUEST/NOT_APPLIED
- D00001.t01 [state] 'There is a new structure called East Depot.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00001.t02 [state] 'East Depot: watch.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00001.t04 [state] 'Please enter Route Red (also known as the red corridor).': VALID/COMMITTED
- D00001.t05 [state] 'Make the red corridor the highest priority now.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00003.t02 [state] 'Important: avoid Zone E.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00004.t01 [state] 'Zone A (also known as sector alpha): inspect.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00004.t02 [state] 'Important: avoid Zone D.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00006.t05 [state] 'Check Rail Yard and check East Depot.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00006.t06 [state] 'On second thought, move that one to Zone G.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00006.t07 [state] 'I mean East Depot.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00007.t04 [parser] 'Make the other one the highest priority now.': no grammar rule matches 'Make the other one the highest priority now'
- D00007.t05 [state] 'Monitor West Station, then inspect Water Plant.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00007.t06 [state] 'Move that one to Zone B (also known as sector bravo).': INVALID_REQUEST/NOT_APPLIED
- D00007.t07 [state] 'I mean West Station.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00008.t04 [parser] 'Actually, make the other one the top priority.': no grammar rule matches 'Actually, make the other one the top priority'
- D00008.t05 [state] 'Inspect Old Mill, then inspect West Station.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00008.t06 [state] 'Move that one to Zone B (also known as sector bravo).': INVALID_REQUEST/NOT_APPLIED
- D00008.t07 [parser] 'I mean Old Mill.': no grammar rule matches 'I mean Old Mill'
- D00009.t03 [state] 'The Zone F patrol.': VALID/COMMITTED
- D00009.t04 [parser] 'Make the other one the top priority now.': no grammar rule matches 'Make the other one the top priority now'
- D00009.t05 [state] 'Scan Water Plant and check East Depot.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00009.t06 [state] 'Move that one to Zone J.': VALID/COMMITTED
- D00009.t07 [state] 'I mean the East Depot inspection.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00010.t01 [state] 'Search Zone B (also known as sector bravo), then patrol Zone J.': VALID/COMMITTED
- D00010.t02 [state] 'On second thought, move that one to Zone G.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00010.t03 [state] 'I mean Zone J.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00010.t04 [parser] 'Make the other one the top priority now.': no grammar rule matches 'Make the other one the top priority now'
- D00010.t05 [state] 'Monitor Rail Yard and check Water Plant.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00010.t06 [state] 'On second thought, move that one to Zone A (also known as sector alpha).': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00010.t07 [parser] 'The last one.': no grammar rule matches 'The last one'
- D00011.t02 [state] 'I want you to survey West Station.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00011.t03 [state] 'Keep the Zone H survey for 5 minutes.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00011.t04 [state] 'Do it for 30 seconds.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00012.t02 [state] 'Also, check West Station.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00012.t03 [state] 'Do the Zone I inspection from 12:00 to 13:00.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00012.t04 [state] 'Keep that for 30 seconds.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00013.t02 [state] 'Survey Rail Yard.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00013.t03 [state] 'Do the Zone I inspection by 11:00.': INVALID_REQUEST/NOT_APPLIED
- D00014.t01 [state] 'Inspect Zone J and put it first.': VALID/COMMITTED
- D00014.t02 [state] 'Also, search South Bridge.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00014.t03 [state] 'Search Zone B (also known as sector bravo) and put it first.': VALID/COMMITTED
- D00014.t05 [parser] 'Actually, make this one the secondary target.': no grammar rule matches 'Actually, make this one the secondary target'
- D00014.t07 [state] 'Make the Zone J inspection priority 2 now.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00015.t01 [state] 'Scan Zone C and put it first.': VALID/COMMITTED
- D00015.t02 [parser] 'Rail Yard: survey.': no grammar rule matches 'Rail Yard: survey'
- D00015.t03 [state] 'Patrol Zone F and put it first.': VALID/COMMITTED
- D00016.t02 [state] 'Please check Old Mill.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00016.t03 [state] 'Do the Old Mill inspection only after the Zone I search.': INVALID_REQUEST/NOT_APPLIED
- D00016.t04 [state] 'Start the Zone I search after the Old Mill inspection.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00016.t05 [state] 'Forget it, drop the Zone I search.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00017.t02 [state] 'Inspect North Tower (also known as the tower).': VALID/COMMITTED
- D00017.t03 [state] 'Start the North Tower inspection after the Zone C search.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00017.t04 [state] 'Start the Zone C search after the North Tower inspection.': VALID/COMMITTED
- D00017.t05 [state] 'Forget it, drop the Zone C search.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00018.t01 [state] 'Zone B (also known as sector bravo): survey.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00018.t02 [state] 'Assign UAV-1 with camera and thermal to the Zone B survey.': UNSUPPORTED_REQUEST/NOT_APPLIED
