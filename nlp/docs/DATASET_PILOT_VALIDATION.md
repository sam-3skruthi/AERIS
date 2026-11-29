# Automatic validation

- dialogues: 64, turns: 378
- hard-check issues: **0** 
- gold execution replay: hard checks `gold_execution_*` (0 issues = every stored state/diff/verdict reproduced by executing the step's gold request)
- resolver agreement with step gold (measurement): request 378/378, state 378/378
- text replay via rule interpreter (diagnostic B0): 108/378
- realization leakage (held-out test shape seen in train): 0
- acceptable semantic overlap (core-pattern test turns sharing a shape with train): 12
- entity-name overlap (train/dev, train/test, dev/test): none
- categories with zero examples: none

## Outcomes

- INVALID_REQUEST/NOT_APPLIED: 48
- NEEDS_CLARIFICATION/NOT_APPLIED: 8
- UNSUPPORTED_REQUEST/NOT_APPLIED: 8
- VALID/COMMITTED: 298
- VALID/NO_CHANGE: 16

## Families by split

- dev: ambiguity_clarification=1, basic_lifecycle=1, constraint_conflict_override=1, declaration_and_alias=1, dependency=1, long_mixed=1, priority_strict=1, reprioritization=1, resource=1, spatial=1, spatial_contradiction=1, task_duplication=1, temporal=1, temporal_conflicts=1, track_deliver_rtb=1, unsupported_and_noop=1
- test: ambiguity_clarification=1, basic_lifecycle=1, constraint_conflict_override=1, declaration_and_alias=1, dependency=1, long_mixed=1, priority_strict=1, reprioritization=1, resource=1, spatial=1, spatial_contradiction=1, task_duplication=1, temporal=1, temporal_conflicts=1, track_deliver_rtb=1, unsupported_and_noop=1
- train: ambiguity_clarification=2, basic_lifecycle=2, constraint_conflict_override=2, declaration_and_alias=2, dependency=2, long_mixed=2, priority_strict=2, reprioritization=2, resource=2, spatial=2, spatial_contradiction=2, task_duplication=2, temporal=2, temporal_conflicts=2, track_deliver_rtb=2, unsupported_and_noop=2

## Hard sets (test): membership counts vs unique turns

- test turns: 94; turns in >=1 hard set: 78; memberships: 122
- reproducibility: 64 dialogues regenerated from seed
- hard_clarification_continuation: 2
- hard_compound: 7
- hard_contradiction: 12
- hard_coreference_ambiguity: 2
- hard_long_context: 5
- hard_priority: 20
- hard_temporal: 9
- hard_unseen_lexical: 27
- hard_unseen_pattern: 36
- hard_unsupported: 2

### Co-membership matrix (test turns; diagonal = membership count)

| | coreference_ambiguity | long_context | unseen_lexical | unseen_pattern | compound | contradiction | temporal | priority | unsupported | clarification_continuation |
|---|---|---|---|---|---|---|---|---|---|---|
| coreference_ambiguity | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| long_context | 0 | 5 | 5 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| unseen_lexical | 0 | 5 | 27 | 5 | 1 | 2 | 1 | 6 | 2 | 0 |
| unseen_pattern | 0 | 0 | 5 | 36 | 2 | 7 | 9 | 2 | 0 | 0 |
| compound | 0 | 0 | 1 | 2 | 7 | 0 | 0 | 5 | 0 | 0 |
| contradiction | 0 | 0 | 2 | 7 | 0 | 12 | 3 | 1 | 0 | 0 |
| temporal | 0 | 0 | 1 | 9 | 0 | 3 | 9 | 0 | 0 | 0 |
| priority | 0 | 2 | 6 | 2 | 5 | 1 | 0 | 20 | 0 | 0 |
| unsupported | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| clarification_continuation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Conflict types by split (contract has 8)

- covered: 8/8; missing: none
- dev: constraint_conflict=3, dependency_conflict=2, priority_conflict=1, reference_conflict=2, resource_conflict=1, spatial_conflict=1, task_conflict=2, temporal_conflict=2
- test: constraint_conflict=3, dependency_conflict=2, priority_conflict=1, reference_conflict=2, resource_conflict=1, spatial_conflict=1, task_conflict=2, temporal_conflict=2
- train: constraint_conflict=6, dependency_conflict=4, priority_conflict=2, reference_conflict=4, resource_conflict=2, spatial_conflict=2, task_conflict=4, temporal_conflict=4

## Categories (all / by split)

- alias: 4 (dev=1, test=1, train=2)
- ambiguity: 8 (dev=2, test=2, train=4)
- clarification_continuation: 8 (dev=2, test=2, train=4)
- clarify: 16 (dev=4, test=4, train=8)
- compound: 28 (dev=7, test=7, train=14)
- conflicting_constraint: 48 (dev=12, test=12, train=24)
- constraint: 12 (dev=3, test=3, train=6)
- coreference: 60 (dev=15, test=15, train=30)
- dependency: 12 (dev=3, test=3, train=6)
- entity_declaration: 8 (dev=2, test=2, train=4)
- long_dialogue: 20 (dev=5, test=5, train=10)
- modify: 76 (dev=19, test=19, train=38)
- no_op: 12 (dev=3, test=3, train=6)
- ood_lexical: 27 (dev=0, test=27, train=0)
- ood_pattern: 36 (dev=0, test=36, train=0)
- override: 8 (dev=2, test=2, train=4)
- priority_update: 80 (dev=20, test=20, train=40)
- remove: 24 (dev=6, test=6, train=12)
- resource: 8 (dev=2, test=2, train=4)
- simple_add: 170 (dev=43, test=42, train=85)
- spatial_reference: 28 (dev=7, test=7, train=14)
- temporal_reference: 36 (dev=9, test=9, train=18)
- unsupported: 8 (dev=2, test=2, train=4)

## Templates

- add.compound.1: 6
- add.compound.2: 1
- add.compound.3: 1
- add.compound.4: 3
- add.compound.5: 5
- add.compound.6: 2
- add.conv.1: 23
- add.conv.2: 19
- add.direct.1: 25
- add.direct.2: 24
- add.ellip.1: 18
- add.held.1: 8
- add.held.2: 2
- add.held.3: 4
- add.held.4: 3
- add.held.compound2: 1
- add.held.compound4: 1
- add.temporal.1: 4
- ans.1: 4
- ans.2: 4
- con.conv.1: 7
- con.direct.1: 4
- con.global.1: 2
- con.global.2: 1
- con.held.2: 1
- con.held.global2: 1
- decl.conv.1: 1
- decl.conv.2: 1
- decl.conv.3: 2
- decl.direct.1: 1
- decl.direct.2: 1
- decl.direct.3: 1
- decl.held.3: 1
- deliver.conv.1: 1
- deliver.direct.1: 2
- deliver.held.1: 1
- dep.conv.1: 3
- dep.direct.1: 6
- dep.held.1: 1
- dep.held.2: 1
- dep.held.3: 1
- move.conv.1: 10
- move.direct.1: 9
- move.held.2: 1
- noop.1: 12
- ovr.compound.1: 2
- ovr.conv.1: 3
- ovr.direct.1: 2
- ovr.held.1: 1
- prio.conv.1: 14
- prio.direct.1: 26
- prio.ref.1: 20
- rel.direct.1: 12
- res.conv.1: 5
- res.direct.1: 3
- rm.conv.1: 10
- rm.direct.1: 11
- rm.held.1: 1
- rm.held.2: 1
- rm.held.3: 1
- rtb.conv.1: 1
- rtb.direct.1: 2
- rtb.held.2: 1
- track.conv.1: 2
- track.direct.1: 1
- track.held.1: 1
- two.conv.1: 1
- two.direct.1: 7
- unsup.1: 8
- win.conv.1: 7
- win.direct.1: 2
- win.held.1: 2
- win.held.2: 1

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
- D00003.t01 [state] 'Check Zone H and patrol Zone A (also known as sector alpha).': VALID/COMMITTED
- D00003.t02 [state] 'On second thought, move that one to Sector 4.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00003.t03 [parser] 'I mean T-1.': no grammar rule matches 'I mean T-1'
- D00003.t04 [state] 'Make the other one the top priority.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00003.t05 [state] 'Scan Brick Hangar and inspect South Bridge.': VALID/COMMITTED
- D00003.t06 [state] 'On second thought, move that one to Sector 5.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00003.t07 [state] 'I mean Brick Hangar.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00004.t02 [state] 'North Tower (also known as the tower): check.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00004.t03 [state] 'Do the Zone G survey by 11:00.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00005.t01 [state] 'The highest priority: patrol Zone E.': VALID/COMMITTED
- D00005.t02 [state] 'I want you to scan Timber Warehouse.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00005.t03 [state] 'Watch Sector 4 and put it first.': VALID/COMMITTED
- D00005.t04 [state] 'Make the Timber Warehouse survey the highest priority now.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00005.t05 [state] 'Make it the secondary target.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00005.t06 [state] 'Make the Sector 4 monitoring the lowest priority.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00005.t07 [state] 'Make the Zone E patrol priority 2 now.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00006.t01 [state] 'I want you to survey Vineyard Area.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00006.t02 [state] 'Stone Bridge: check.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00006.t03 [state] 'Start the Stone Bridge inspection after the Vineyard Area survey.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00006.t04 [state] 'Do the Vineyard Area survey only after the Stone Bridge inspection.': VALID/COMMITTED
- D00007.t01 [state] 'I want you to scan Sector 3.': VALID/COMMITTED
- D00007.t02 [state] 'Use UAV-1 (camera and thermal) for the Sector 3 survey.': VALID/COMMITTED
- D00007.t03 [state] 'Use UAV-2 (camera) for it.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00007.t04 [state] 'Inspect Water Plant.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00008.t01 [state] 'I want you to monitor Orchard Field.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00008.t02 [state] 'There is a new zone called Zone C.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00008.t03 [state] 'Orchard Field is inside Zone C.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00008.t05 [parser] 'I want you to search Rail Yard.': no grammar rule matches 'I want you to search Rail Yard'
- D00009.t04 [state] 'Scan Pump House.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00009.t05 [state] 'Deploy the ground robots to Pump House.': INVALID_REQUEST/NOT_APPLIED
- D00010.t01 [state] 'The top priority: monitor Zone D.': VALID/COMMITTED
- D00010.t02 [state] 'Also, check East Depot.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00010.t03 [state] 'Make that one the highest priority now.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00010.t04 [state] 'Important: do not enter Zone J.': VALID/COMMITTED
- D00010.t05 [state] 'I want you to enter Cedar Lane as a backup.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00010.t06 [state] 'On second thought, move the East Depot inspection to Zone A (also known as sector alpha).': NEEDS_CLARIFICATION/NOT_APPLIED
- D00010.t10 [state] 'Forget it, cancel the Zone D monitoring.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00010.t11 [state] 'Actually, make the other one the lowest priority.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00010.t13 [parser] 'Actually, make this one the lowest priority.': no grammar rule matches 'Actually, make this one the lowest priority'
- D00011.t01 [state] 'Keep on the red pickup: follow it along Iron Corridor.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00011.t02 [state] 'Get the medical kit over to Waypoint One: deliver it there.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00011.t03 [state] 'Make it the highest priority.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00011.t04 [state] 'Return to Base Camp by 11:00.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00011.t05 [state] 'Actually, make the Iron Corridor tracking the secondary target.': INVALID_REQUEST/NOT_APPLIED
- D00011.t06 [state] 'Drop the Base Camp return.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00012.t02 [parser] 'Rail Yard: monitor from 09:00 to 09:30.': no grammar rule matches 'Rail Yard: monitor from 09:00 to 09:30'
- D00012.t03 [state] 'Start the Rail Yard monitoring after the Sector 6 inspection.': UNSUPPORTED_REQUEST/NOT_APPLIED
- D00013.t01 [state] 'Survey Paddock Area and make it the top priority.': NEEDS_CLARIFICATION/NOT_APPLIED
- D00013.t02 [state] 'Watch North Tower (also known as the tower) and make it the secondary target.': INVALID_REQUEST/NOT_APPLIED
