# Automatic validation

- dialogues: 1260, turns: 7856
- hard-check issues: **0** 
- gold execution replay: hard checks `gold_execution_*` (0 issues = every stored state/diff/verdict reproduced by executing the step's gold request)
- resolver agreement with step gold (measurement): request 7856/7856, state 7856/7856
- text replay via rule interpreter (diagnostic B0): 2542/7856
- realization leakage (held-out test shape seen in train): 2
- acceptable semantic overlap (core-pattern test turns sharing a shape with train): 454
- entity-name overlap (train/dev, train/test, dev/test): none
- categories with zero examples: none

## Outcomes

- INVALID_REQUEST/NOT_APPLIED: 900
- NEEDS_CLARIFICATION/NOT_APPLIED: 300
- UNSUPPORTED_REQUEST/NOT_APPLIED: 300
- VALID/COMMITTED: 5876
- VALID/NO_CHANGE: 480

## Families by split

- dev: ambiguity_clarification=30, basic_lifecycle=6, constraint_conflict_override=24, declaration_and_alias=6, dependency=12, long_mixed=24, priority_strict=12, reprioritization=12, resource=12, spatial=12, spatial_contradiction=12, task_duplication=12, temporal=18, temporal_conflicts=18, track_deliver_rtb=12, unsupported_and_noop=30
- test: ambiguity_clarification=30, basic_lifecycle=6, constraint_conflict_override=24, declaration_and_alias=6, dependency=12, long_mixed=24, priority_strict=12, reprioritization=12, resource=12, spatial=12, spatial_contradiction=12, task_duplication=12, temporal=18, temporal_conflicts=18, track_deliver_rtb=12, unsupported_and_noop=30
- train: ambiguity_clarification=90, basic_lifecycle=18, constraint_conflict_override=72, declaration_and_alias=18, dependency=36, long_mixed=72, priority_strict=36, reprioritization=36, resource=36, spatial=36, spatial_contradiction=36, task_duplication=36, temporal=54, temporal_conflicts=54, track_deliver_rtb=36, unsupported_and_noop=90

## Hard sets (test): membership counts vs unique turns

- test turns: 1569; turns in >=1 hard set: 1381; memberships: 2501
- reproducibility: 1260 dialogues regenerated from seed
- hard_clarification_continuation: 60
- hard_compound: 132
- hard_contradiction: 180
- hard_coreference_ambiguity: 60
- hard_long_context: 120
- hard_priority: 294
- hard_temporal: 162
- hard_unseen_lexical: 704
- hard_unseen_pattern: 729
- hard_unsupported: 60

### Co-membership matrix (test turns; diagonal = membership count)

| | coreference_ambiguity | long_context | unseen_lexical | unseen_pattern | compound | contradiction | temporal | priority | unsupported | clarification_continuation |
|---|---|---|---|---|---|---|---|---|---|---|
| coreference_ambiguity | 60 | 0 | 24 | 32 | 0 | 0 | 0 | 0 | 0 | 0 |
| long_context | 0 | 120 | 75 | 36 | 0 | 0 | 0 | 48 | 0 | 0 |
| unseen_lexical | 24 | 75 | 704 | 345 | 67 | 66 | 46 | 159 | 32 | 0 |
| unseen_pattern | 32 | 36 | 345 | 729 | 70 | 99 | 103 | 38 | 30 | 32 |
| compound | 0 | 0 | 67 | 70 | 132 | 0 | 0 | 72 | 0 | 0 |
| contradiction | 0 | 0 | 66 | 99 | 0 | 180 | 60 | 12 | 0 | 0 |
| temporal | 0 | 0 | 46 | 103 | 0 | 60 | 162 | 0 | 0 | 0 |
| priority | 0 | 48 | 159 | 38 | 72 | 12 | 0 | 294 | 0 | 0 |
| unsupported | 0 | 0 | 32 | 30 | 0 | 0 | 0 | 0 | 60 | 0 |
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
- ood_lexical: 704 (dev=0, test=704, train=0)
- ood_pattern: 729 (dev=0, test=729, train=0)
- override: 240 (dev=48, test=48, train=144)
- priority_update: 1470 (dev=294, test=294, train=882)
- remove: 390 (dev=78, test=78, train=234)
- resource: 120 (dev=24, test=24, train=72)
- simple_add: 3356 (dev=673, test=669, train=2014)
- spatial_reference: 450 (dev=90, test=90, train=270)
- temporal_reference: 810 (dev=162, test=162, train=486)
- unsupported: 300 (dev=60, test=60, train=180)

## Templates

- add.compound.1: 58
- add.compound.2: 47
- add.compound.3: 59
- add.compound.4: 48
- add.compound.5: 57
- add.compound.6: 53
- add.conv.1: 406
- add.conv.2: 415
- add.direct.1: 484
- add.direct.2: 513
- add.ellip.1: 345
- add.held.1: 62
- add.held.2: 75
- add.held.3: 69
- add.held.4: 65
- add.held.compound: 11
- add.held.compound2: 13
- add.held.compound3: 7
- add.held.compound4: 7
- add.temporal.1: 52
- ans.1: 135
- ans.2: 133
- ans.held.1: 6
- ans.held.2: 8
- ans.held.3: 18
- con.conv.1: 113
- con.direct.1: 154
- con.global.1: 46
- con.global.2: 31
- con.held.1: 8
- con.held.2: 11
- con.held.3: 14
- con.held.global: 4
- con.held.global2: 9
- decl.conv.1: 16
- decl.conv.2: 13
- decl.conv.3: 17
- decl.direct.1: 14
- decl.direct.2: 13
- decl.direct.3: 5
- decl.held.1: 3
- decl.held.2: 2
- decl.held.3: 3
- decl.held.4: 4
- deliver.conv.1: 29
- deliver.direct.1: 25
- deliver.held.1: 2
- deliver.held.2: 4
- dep.conv.1: 96
- dep.direct.1: 85
- dep.held.1: 7
- dep.held.2: 7
- dep.held.3: 15
- move.conv.1: 236
- move.direct.1: 222
- move.held.2: 52
- noop.1: 378
- noop.held.1: 16
- noop.held.2: 10
- noop.held.3: 16
- ovr.compound.1: 101
- ovr.conv.1: 87
- ovr.direct.1: 28
- ovr.held.1: 11
- ovr.held.2: 11
- ovr.held.3: 2
- prio.conv.1: 389
- prio.direct.1: 367
- prio.ref.1: 354
- rel.direct.1: 161
- rel.held.1: 7
- rel.held.2: 4
- rel.held.3: 8
- res.conv.1: 50
- res.direct.1: 60
- res.held.1: 1
- res.held.2: 9
- rm.conv.1: 193
- rm.direct.1: 158
- rm.held.1: 18
- rm.held.2: 9
- rm.held.3: 12
- rtb.conv.1: 25
- rtb.direct.1: 29
- rtb.held.1: 2
- rtb.held.2: 2
- rtb.held.3: 2
- track.conv.1: 26
- track.direct.1: 28
- track.held.1: 3
- track.held.2: 3
- two.conv.1: 130
- two.direct.1: 138
- two.held.1: 7
- two.held.2: 11
- two.held.3: 14
- unsup.1: 270
- unsup.held.1: 6
- unsup.held.2: 9
- unsup.held.3: 15
- win.conv.1: 119
- win.direct.1: 116
- win.held.1: 13
- win.held.2: 11
- win.held.3: 11

## Text-replay disagreements (diagnostic)

- D00000.t02 [state] 'Stone Bridge: survey.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00000.t03 [state] 'Make it the top priority.': VALID/COMMITTED
- D00000.t04 [state] 'On second thought, move the Zone D search to Sector 5.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00000.t05 [state] 'Forget it, drop the Stone Bridge survey.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00001.t01 [state] 'Create a new structure named South Bridge.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00001.t02 [state] 'Also, inspect South Bridge.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00001.t03 [state] 'Search Basin Field as backup.': VALID/COMMITTED
- D00001.t04 [state] 'Please enter Route Red (also known as the red corridor).': VALID/COMMITTED
- D00001.t05 [state] 'Make the red corridor the top priority now.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00002.t01 [state] 'Also, monitor Zone B (also known as sector bravo).': VALID/COMMITTED
- D00002.t02 [state] 'Important: do not enter Sector 3.': VALID/COMMITTED
- D00003.t01 [state] 'I want you to survey Vineyard Area.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00003.t02 [state] 'Important: avoid Zone H.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00004.t01 [state] 'I want you to monitor Orchard Field.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00005.t02 [state] 'Important: avoid Zone D.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00006.t01 [state] 'Check Zone H and patrol Zone A (also known as sector alpha).': VALID/COMMITTED
- D00006.t05 [state] 'Check Old Mill, then inspect Fuel Depot.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00006.t06 [state] 'On second thought, move that one to Quarry Field.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00006.t07 [parser] 'The last one.': no grammar rule matches 'The last one'
- D00007.t01 [state] 'Search Paddock Area and patrol Zone F.': VALID/COMMITTED
- D00007.t03 [state] 'Zone F.': VALID/COMMITTED
- D00007.t05 [state] 'Survey North Tower (also known as the tower), then check Wind Turbine.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00007.t06 [state] 'Move that one to Zone I.': INVALID_REQUEST/NOT_APPLIED
- D00007.t07 [parser] 'Wind Turbine.': no grammar rule matches 'Wind Turbine'
- D00008.t01 [state] 'Watch Sector 6 and patrol Vineyard Area.': VALID/COMMITTED
- D00008.t04 [parser] 'Actually, make the other one the top priority.': no grammar rule matches 'Actually, make the other one the top priority'
- D00008.t06 [state] 'On second thought, move that one to Zone I.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00008.t07 [parser] 'I mean the last one.': no grammar rule matches 'I mean the last one'
- D00009.t01 [state] 'Watch Meadow Area and patrol Zone G.': VALID/COMMITTED
- D00009.t03 [state] 'T-1.': VALID/COMMITTED
- D00009.t05 [state] 'Survey Old Mill, then inspect Clock Tower.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00009.t06 [state] 'Move that one to Zone H.': INVALID_REQUEST/NOT_APPLIED
- D00009.t07 [state] 'The Clock Tower inspection.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00010.t02 [state] 'On second thought, move that one to Zone C.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00010.t03 [parser] 'I mean T-1.': no grammar rule matches 'I mean T-1'
- D00010.t04 [parser] 'Actually, make the other one the top priority.': no grammar rule matches 'Actually, make the other one the top priority'
- D00010.t05 [state] 'Inspect Timber Warehouse and check North Tower (also known as the tower).': VALID/COMMITTED
- D00010.t06 [state] 'On second thought, move that one to Zone F.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00010.t07 [parser] 'The last one.': no grammar rule matches 'The last one'
- D00011.t02 [parser] 'I want you to survey Water Plant.': no grammar rule matches 'I want you to survey Water Plant'
- D00011.t03 [state] 'Do the Zone G survey by 11:00.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00012.t01 [state] 'I want you to watch Vineyard Area from 09:00 to 09:30.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00012.t02 [state] 'Rail Yard: monitor.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00012.t03 [state] 'Keep the Vineyard Area monitoring by 11:00.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00012.t04 [state] 'Do that for 30 seconds.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00013.t02 [parser] 'Rail Yard: watch.': no grammar rule matches 'Rail Yard: watch'
- D00013.t03 [state] 'Do the Sector 5 monitoring by 11:00.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00013.t04 [parser] 'Do it for 30 seconds.': no grammar rule matches 'Do it for 30 seconds'
- D00014.t01 [state] 'The highest priority: patrol Zone E.': VALID/COMMITTED
- D00014.t02 [state] 'East Depot: inspect.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00014.t03 [state] 'The highest priority: scan Plaza Sector.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00014.t04 [state] 'Make the East Depot inspection the top priority.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00014.t05 [state] 'Make that second priority now.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00014.t06 [state] 'Make the Plaza Sector survey the lowest priority.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00014.t07 [state] 'Make the Zone E patrol priority level 2 now.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00015.t01 [state] 'The top priority: monitor Zone D.': VALID/COMMITTED
- D00015.t02 [state] 'Please survey Water Plant.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00015.t03 [state] 'Put the Plaza Sector survey first.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00015.t04 [state] 'Actually, make the Water Plant survey the top priority.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00015.t05 [state] 'Actually, make this one second priority.': NEEDS_CLARIFICATION/NOT_APPLIED

## Realization leakage

- `put the ENT search first` (D00057.t03)
- `put the ENT monitoring first` (D01106.t01)
