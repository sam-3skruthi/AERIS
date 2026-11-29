# Gold / realization audit chain

Sample of 8 dialogues (seed 0). Every turn shows: structured step -> gold canonical request -> expected diff/state -> realization -> resolver output -> replayed state -> equality. Gold never depends on the resolver; the last columns are a measurement.

## D00002 — constraint_conflict_override (train, seed 263450072718454)

### t01 `Also, monitor Zone B (also known as sector bravo).`

1. **step**: ADD task monitor @ Z-B (declares Z-B)
2. **gold request**: op=ADD resolution=VALID entities=Z-B tasks=T-1:monitor@Z-B:pNone
3. **expected**: v0->v1 VALID/COMMITTED diff +T-1,Z-B
4. **realization**: `add.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-B tasks=T-1:monitor@Z-B:pNone
6. **replayed**: VALID/COMMITTED v1
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (VALID/COMMITTED)

### t02 `Important: do not enter Sector 3.`

1. **step**: ADD constraint avoid_zone @ Z-3
2. **gold request**: op=ADD resolution=VALID entities=Z-3 constraints=avoid_zone@Z-3
3. **expected**: v1->v2 VALID/COMMITTED diff +C-1,Z-3
4. **realization**: `con.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-3 constraints=avoid_zone@Z-3
6. **replayed**: VALID/COMMITTED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (VALID/COMMITTED)

### t03 `Fly to Sector 3 for 30 seconds.`

1. **step**: ADD task traverse @ Z-3 window={'duration_s': 30}
2. **gold request**: op=ADD resolution=VALID tasks=T-2:traverse@Z-3:pNone windows=T-2:{'duration_s': 30}
3. **expected**: v2->v2 INVALID_REQUEST/NOT_APPLIED diff (none)
4. **realization**: `add.direct.1` (direct, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID tasks=T-2:traverse@Z-3:pNone windows=T-2:{'duration_s': 30}
6. **replayed**: INVALID_REQUEST/NOT_APPLIED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (INVALID_REQUEST/NOT_APPLIED)

### t04 `Override that restriction and fly to Sector 3 for 30 seconds.`

1. **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-3 window={'duration_s': 30}
2. **gold request**: op=OVERRIDE resolution=VALID tasks=T-2:traverse@Z-3:pNone windows=T-2:{'duration_s': 30} override=C-1
3. **expected**: v2->v3 VALID/COMMITTED diff +T-2,TW-1 ~C-1(status: 'active'->'overridden')
4. **realization**: `ovr.compound.1` (override, core/core)
5. **resolver (from gold raw turn)**: op=OVERRIDE resolution=VALID tasks=T-2:traverse@Z-3:pNone windows=T-2:{'duration_s': 30} override=C-1
6. **replayed**: VALID/COMMITTED v3
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

## D00016 — basic_lifecycle (test, seed 190058447434069)

### t01 `Also, search Zone U.`

1. **step**: ADD task search @ Z-U (declares Z-U)
2. **gold request**: op=ADD resolution=VALID entities=Z-U tasks=T-1:search@Z-U:pNone
3. **expected**: v0->v1 VALID/COMMITTED diff +T-1,Z-U
4. **realization**: `add.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-U tasks=T-1:search@Z-U:pNone
6. **replayed**: VALID/COMMITTED v1
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t02 `Also, patrol Cable Mast.`

1. **step**: ADD task patrol @ S-CABLE (declares S-CABLE)
2. **gold request**: op=ADD resolution=VALID entities=S-CABLE tasks=T-2:patrol@S-CABLE:pNone
3. **expected**: v1->v2 VALID/COMMITTED diff +T-2,S-CABLE
4. **realization**: `add.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=S-CABLE tasks=T-2:patrol@S-CABLE:pNone
6. **replayed**: VALID/COMMITTED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

### t03 `Make that the highest priority.`

1. **step**: MODIFY T-2 rank=1 (ref 'that')
2. **gold request**: op=MODIFY resolution=VALID changes=T-2:{'priority': 1, 'clear': ()}
3. **expected**: v2->v3 VALID/COMMITTED diff ~T-2(priority: None->1)
4. **realization**: `prio.direct.1` (direct, core/core)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID changes=T-2:{'priority': 1, 'clear': ()}
6. **replayed**: VALID/COMMITTED v3
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

### t04 `On second thought, move the Zone U search to Zone Y.`

1. **step**: MODIFY T-1 target -> Z-Y (ref 'the Zone U search')
2. **gold request**: op=MODIFY resolution=VALID entities=Z-Y changes=T-1:{'target': 'Z-Y', 'clear': ()}
3. **expected**: v3->v4 VALID/COMMITTED diff +Z-Y ~T-1(target: 'Z-U'->'Z-Y')
4. **realization**: `move.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID entities=Z-Y changes=T-1:{'target': 'Z-Y', 'clear': ()}
6. **replayed**: VALID/COMMITTED v4
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

### t05 `Forget it, drop the Cable Mast patrol.`

1. **step**: REMOVE T-2 (ref 'the Cable Mast patrol')
2. **gold request**: op=REMOVE resolution=VALID remove=T-2
3. **expected**: v4->v5 VALID/COMMITTED diff ~T-2(status: 'active'->'cancelled')
4. **realization**: `rm.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=REMOVE resolution=VALID remove=T-2
6. **replayed**: VALID/COMMITTED v5
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

## D00026 — long_mixed (test, seed 169155449714381)

### t01 `Number one: look for Glacier Sector.`

1. **step**: ADD task search @ Z-GLACIER (declares Z-GLACIER) rank=1
2. **gold request**: op=ADD resolution=VALID entities=Z-GLACIER tasks=T-1:search@Z-GLACIER:p1
3. **expected**: v0->v1 VALID/COMMITTED diff +T-1,Z-GLACIER
4. **realization**: `add.compound.5` (compound, core/held_out)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-GLACIER tasks=T-1:search@Z-GLACIER:p1
6. **replayed**: VALID/COMMITTED v1
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

### t02 `Cable Mast: examine.`

1. **step**: ADD task inspect @ S-CABLE (declares S-CABLE)
2. **gold request**: op=ADD resolution=VALID entities=S-CABLE tasks=T-2:inspect@S-CABLE:pNone
3. **expected**: v1->v2 VALID/COMMITTED diff +T-2,S-CABLE
4. **realization**: `add.ellip.1` (elliptical, core/held_out)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=S-CABLE tasks=T-2:inspect@S-CABLE:pNone
6. **replayed**: VALID/COMMITTED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (UNSUPPORTED_REQUEST/NOT_APPLIED)

### t03 `Set that one the main target now.`

1. **step**: MODIFY T-2 rank=1 (ref 'that one')
2. **gold request**: op=MODIFY resolution=VALID changes=T-2:{'priority': 1, 'clear': ()},T-1:{'priority': 2, 'clear': ()}
3. **expected**: v2->v3 VALID/COMMITTED diff ~T-1(priority: 1->2) ~T-2(priority: None->1)
4. **realization**: `prio.ref.1` (reference, core/held_out)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID changes=T-2:{'priority': 1, 'clear': ()},T-1:{'priority': 2, 'clear': ()}
6. **replayed**: VALID/COMMITTED v3
7. **equality**: request EQUAL, state EQUAL; text replay (rules): ParserError: no grammar rule matches 'Set that one the main target now'

### t04 `Stay out of Zone T.`

1. **step**: ADD constraint avoid_zone @ Z-T
2. **gold request**: op=ADD resolution=VALID entities=Z-T constraints=avoid_zone@Z-T
3. **expected**: v3->v4 VALID/COMMITTED diff +C-1,Z-T
4. **realization**: `con.direct.1` (direct, core/held_out)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-T constraints=avoid_zone@Z-T
6. **replayed**: VALID/COMMITTED v4
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t05 `Please proceed to Route Scarlet as reserve.`

1. **step**: ADD task traverse @ R-SCARLET (declares R-SCARLET) role=backup
2. **gold request**: op=ADD resolution=VALID entities=R-SCARLET tasks=T-3:traverse@R-SCARLET:pNone
3. **expected**: v4->v5 VALID/COMMITTED diff +T-3,R-SCARLET
4. **realization**: `add.direct.2` (direct, core/held_out)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=R-SCARLET tasks=T-3:traverse@R-SCARLET:pNone
6. **replayed**: VALID/COMMITTED v5
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t06 `Redirect the Cable Mast inspection to Sector 36.`

1. **step**: MODIFY T-2 target -> Z-36 (ref 'the Cable Mast inspection')
2. **gold request**: op=MODIFY resolution=VALID entities=Z-36 changes=T-2:{'target': 'Z-36', 'clear': ()}
3. **expected**: v5->v6 VALID/COMMITTED diff +Z-36 ~T-2(target: 'S-CABLE'->'Z-36')
4. **realization**: `move.direct.1` (reference, core/held_out)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID entities=Z-36 changes=T-2:{'target': 'Z-36', 'clear': ()}
6. **replayed**: VALID/COMMITTED v6
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t07 `Copy, carry on.`

1. **step**: NO_OP
2. **gold request**: op=NO_OP resolution=VALID
3. **expected**: v6->v6 VALID/NO_CHANGE diff (none)
4. **realization**: `noop.1` (direct, core/core)
5. **resolver (from gold raw turn)**: op=NO_OP resolution=VALID
6. **replayed**: VALID/NO_CHANGE v6
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/NO_CHANGE)

### t08 `Please head to Zone T.`

1. **step**: ADD task traverse @ Z-T
2. **gold request**: op=ADD resolution=VALID tasks=T-4:traverse@Z-T:pNone
3. **expected**: v6->v6 INVALID_REQUEST/NOT_APPLIED diff (none)
4. **realization**: `add.direct.2` (direct, core/held_out)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID tasks=T-4:traverse@Z-T:pNone
6. **replayed**: INVALID_REQUEST/NOT_APPLIED v6
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (INVALID_REQUEST/NOT_APPLIED)

### t09 `Waive that restriction; head to Zone T for 30 seconds.`

1. **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-T window={'duration_s': 30}
2. **gold request**: op=OVERRIDE resolution=VALID tasks=T-4:traverse@Z-T:pNone windows=T-4:{'duration_s': 30} override=C-1
3. **expected**: v6->v7 VALID/COMMITTED diff +T-4,TW-1 ~C-1(status: 'active'->'overridden')
4. **realization**: `ovr.conv.1` (conversational, core/held_out)
5. **resolver (from gold raw turn)**: op=OVERRIDE resolution=VALID tasks=T-4:traverse@Z-T:pNone windows=T-4:{'duration_s': 30} override=C-1
6. **replayed**: VALID/COMMITTED v7
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t10 `Scrap the Glacier Sector search.`

1. **step**: REMOVE T-1 (ref 'the Glacier Sector search')
2. **gold request**: op=REMOVE resolution=VALID remove=T-1
3. **expected**: v7->v8 VALID/COMMITTED diff ~T-1(status: 'active'->'cancelled')
4. **realization**: `rm.direct.1` (direct, core/held_out)
5. **resolver (from gold raw turn)**: op=REMOVE resolution=VALID remove=T-1
6. **replayed**: VALID/COMMITTED v8
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t11 `Set the other one the last priority.`

1. **step**: MODIFY T-4 rank=last (ref 'the other one')
2. **gold request**: op=MODIFY resolution=VALID changes=T-4:{'priority': 2, 'clear': ()}
3. **expected**: v8->v9 VALID/COMMITTED diff ~T-4(priority: None->2)
4. **realization**: `prio.direct.1` (direct, core/held_out)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID changes=T-4:{'priority': 2, 'clear': ()}
6. **replayed**: VALID/COMMITTED v9
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t12 `Loiter Waypoint Uniform.`

1. **step**: ADD task hold @ W-UNIFORM (declares W-UNIFORM)
2. **gold request**: op=ADD resolution=VALID entities=W-UNIFORM tasks=T-5:hold@W-UNIFORM:pNone
3. **expected**: v9->v10 VALID/COMMITTED diff +T-5,W-UNIFORM
4. **realization**: `add.direct.1` (direct, core/held_out)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=W-UNIFORM tasks=T-5:hold@W-UNIFORM:pNone
6. **replayed**: VALID/COMMITTED v10
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t13 `Actually, set it the last priority.`

1. **step**: MODIFY T-5 rank=last (ref 'it')
2. **gold request**: op=MODIFY resolution=VALID changes=T-5:{'priority': 3, 'clear': ()}
3. **expected**: v10->v11 VALID/COMMITTED diff ~T-5(priority: None->3)
4. **realization**: `prio.conv.1` (conversational, core/held_out)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID changes=T-5:{'priority': 3, 'clear': ()}
6. **replayed**: VALID/COMMITTED v11
7. **equality**: request EQUAL, state EQUAL; text replay (rules): ParserError: no grammar rule matches 'Actually, set it the last priority'

## D00031 — task_duplication (test, seed 41372389869903)

### t01 `Next up, Relay Area needs an inspection.`

1. **step**: ADD task inspect @ Z-RELAY (declares Z-RELAY)
2. **gold request**: op=ADD resolution=VALID entities=Z-RELAY tasks=T-1:inspect@Z-RELAY:pNone
3. **expected**: v0->v1 VALID/COMMITTED diff +T-1,Z-RELAY
4. **realization**: `add.held.1` (conversational, held_out/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-RELAY tasks=T-1:inspect@Z-RELAY:pNone
6. **replayed**: VALID/COMMITTED v1
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (UNSUPPORTED_REQUEST/NOT_APPLIED)

### t02 `Next up, Sector 38 needs an inspection.`

1. **step**: ADD task inspect @ Z-38 (declares Z-38)
2. **gold request**: op=ADD resolution=VALID entities=Z-38 tasks=T-2:inspect@Z-38:pNone
3. **expected**: v1->v2 VALID/COMMITTED diff +T-2,Z-38
4. **realization**: `add.held.1` (conversational, held_out/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-38 tasks=T-2:inspect@Z-38:pNone
6. **replayed**: VALID/COMMITTED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (UNSUPPORTED_REQUEST/NOT_APPLIED)

### t03 `Go ahead and inspect Relay Area.`

1. **step**: ADD task inspect @ Z-RELAY
2. **gold request**: op=ADD resolution=VALID tasks=T-3:inspect@Z-RELAY:pNone
3. **expected**: v2->v2 INVALID_REQUEST/NOT_APPLIED diff (none)
4. **realization**: `add.held.3` (direct, held_out/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID tasks=T-3:inspect@Z-RELAY:pNone
6. **replayed**: INVALID_REQUEST/NOT_APPLIED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): ParserError: no grammar rule matches 'Go ahead'

### t04 `Change of plan: move the Sector 38 inspection over to Relay Area.`

1. **step**: MODIFY T-2 target -> Z-RELAY (ref 'the Sector 38 inspection')
2. **gold request**: op=MODIFY resolution=VALID changes=T-2:{'target': 'Z-RELAY', 'clear': ()}
3. **expected**: v2->v2 INVALID_REQUEST/NOT_APPLIED diff (none)
4. **realization**: `move.held.2` (conversational, held_out/core)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID changes=T-2:{'target': 'Z-RELAY', 'clear': ()}
6. **replayed**: INVALID_REQUEST/NOT_APPLIED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (UNSUPPORTED_REQUEST/NOT_APPLIED)

### t05 `Relay Area, check it as backup.`

1. **step**: ADD task inspect @ Z-RELAY role=backup
2. **gold request**: op=ADD resolution=VALID tasks=T-3:inspect@Z-RELAY:pNone
3. **expected**: v2->v3 VALID/COMMITTED diff +T-3
4. **realization**: `add.held.2` (elliptical, held_out/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID tasks=T-3:inspect@Z-RELAY:pNone
6. **replayed**: VALID/COMMITTED v3
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (UNSUPPORTED_REQUEST/NOT_APPLIED)

### t06 `We no longer need the Sector 38 inspection; cancel it.`

1. **step**: REMOVE T-2 (ref 'the Sector 38 inspection')
2. **gold request**: op=REMOVE resolution=VALID remove=T-2
3. **expected**: v3->v4 VALID/COMMITTED diff ~T-2(status: 'active'->'cancelled')
4. **realization**: `rm.held.1` (conversational, held_out/core)
5. **resolver (from gold raw turn)**: op=REMOVE resolution=VALID remove=T-2
6. **replayed**: VALID/COMMITTED v4
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (UNSUPPORTED_REQUEST/NOT_APPLIED)

## D00032 — basic_lifecycle (train, seed 152721505666544)

### t01 `Please search Zone C.`

1. **step**: ADD task search @ Z-C (declares Z-C)
2. **gold request**: op=ADD resolution=VALID entities=Z-C tasks=T-1:search@Z-C:pNone
3. **expected**: v0->v1 VALID/COMMITTED diff +T-1,Z-C
4. **realization**: `add.direct.2` (direct, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-C tasks=T-1:search@Z-C:pNone
6. **replayed**: VALID/COMMITTED v1
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t02 `Timber Warehouse: scan.`

1. **step**: ADD task survey @ S-TIMBER (declares S-TIMBER)
2. **gold request**: op=ADD resolution=VALID entities=S-TIMBER tasks=T-2:survey@S-TIMBER:pNone
3. **expected**: v1->v2 VALID/COMMITTED diff +T-2,S-TIMBER
4. **realization**: `add.ellip.1` (elliptical, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=S-TIMBER tasks=T-2:survey@S-TIMBER:pNone
6. **replayed**: VALID/COMMITTED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (UNSUPPORTED_REQUEST/NOT_APPLIED)

### t03 `Make this one the top priority.`

1. **step**: MODIFY T-2 rank=1 (ref 'this one')
2. **gold request**: op=MODIFY resolution=VALID changes=T-2:{'priority': 1, 'clear': ()}
3. **expected**: v2->v3 VALID/COMMITTED diff ~T-2(priority: None->1)
4. **realization**: `prio.direct.1` (direct, core/core)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID changes=T-2:{'priority': 1, 'clear': ()}
6. **replayed**: VALID/COMMITTED v3
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (VALID/COMMITTED)

### t04 `Move the Zone C search to Zone J.`

1. **step**: MODIFY T-1 target -> Z-J (ref 'the Zone C search')
2. **gold request**: op=MODIFY resolution=VALID entities=Z-J changes=T-1:{'target': 'Z-J', 'clear': ()}
3. **expected**: v3->v4 VALID/COMMITTED diff +Z-J ~T-1(target: 'Z-C'->'Z-J')
4. **realization**: `move.direct.1` (reference, core/core)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID entities=Z-J changes=T-1:{'target': 'Z-J', 'clear': ()}
6. **replayed**: VALID/COMMITTED v4
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t05 `Forget it, drop the Timber Warehouse survey.`

1. **step**: REMOVE T-2 (ref 'the Timber Warehouse survey')
2. **gold request**: op=REMOVE resolution=VALID remove=T-2
3. **expected**: v4->v5 VALID/COMMITTED diff ~T-2(status: 'active'->'cancelled')
4. **realization**: `rm.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=REMOVE resolution=VALID remove=T-2
6. **replayed**: VALID/COMMITTED v5
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

## D00048 — basic_lifecycle (dev, seed 194938690006692)

### t01 `Also, search Terrace Sector.`

1. **step**: ADD task search @ Z-TERRACE (declares Z-TERRACE)
2. **gold request**: op=ADD resolution=VALID entities=Z-TERRACE tasks=T-1:search@Z-TERRACE:pNone
3. **expected**: v0->v1 VALID/COMMITTED diff +T-1,Z-TERRACE
4. **realization**: `add.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-TERRACE tasks=T-1:search@Z-TERRACE:pNone
6. **replayed**: VALID/COMMITTED v1
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

### t02 `Also, monitor River Bridge.`

1. **step**: ADD task monitor @ S-RIVER (declares S-RIVER)
2. **gold request**: op=ADD resolution=VALID entities=S-RIVER tasks=T-2:monitor@S-RIVER:pNone
3. **expected**: v1->v2 VALID/COMMITTED diff +T-2,S-RIVER
4. **realization**: `add.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=S-RIVER tasks=T-2:monitor@S-RIVER:pNone
6. **replayed**: VALID/COMMITTED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

### t03 `Make that the top priority now.`

1. **step**: MODIFY T-2 rank=1 (ref 'that')
2. **gold request**: op=MODIFY resolution=VALID changes=T-2:{'priority': 1, 'clear': ()}
3. **expected**: v2->v3 VALID/COMMITTED diff ~T-2(priority: None->1)
4. **realization**: `prio.ref.1` (reference, core/core)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID changes=T-2:{'priority': 1, 'clear': ()}
6. **replayed**: VALID/COMMITTED v3
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

### t04 `Move the Terrace Sector search to Sector 25.`

1. **step**: MODIFY T-1 target -> Z-25 (ref 'the Terrace Sector search')
2. **gold request**: op=MODIFY resolution=VALID entities=Z-25 changes=T-1:{'target': 'Z-25', 'clear': ()}
3. **expected**: v3->v4 VALID/COMMITTED diff +Z-25 ~T-1(target: 'Z-TERRACE'->'Z-25')
4. **realization**: `move.direct.1` (reference, core/core)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID entities=Z-25 changes=T-1:{'target': 'Z-25', 'clear': ()}
6. **replayed**: VALID/COMMITTED v4
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

### t05 `Drop the River Bridge monitoring.`

1. **step**: REMOVE T-2 (ref 'the River Bridge monitoring')
2. **gold request**: op=REMOVE resolution=VALID remove=T-2
3. **expected**: v4->v5 VALID/COMMITTED diff ~T-2(status: 'active'->'cancelled')
4. **realization**: `rm.direct.1` (direct, core/core)
5. **resolver (from gold raw turn)**: op=REMOVE resolution=VALID remove=T-2
6. **replayed**: VALID/COMMITTED v5
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

## D00049 — declaration_and_alias (dev, seed 24072120862098)

### t01 `Register Ferry Terminal as a structure.`

1. **step**: DECLARE entity S-FERRY-TERMINAL (structure)
2. **gold request**: op=ADD resolution=VALID entities=S-FERRY-TERMINAL
3. **expected**: v0->v1 VALID/COMMITTED diff +S-FERRY-TERMINAL
4. **realization**: `decl.direct.3` (direct, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=S-FERRY-TERMINAL
6. **replayed**: VALID/COMMITTED v1
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (UNSUPPORTED_REQUEST/NOT_APPLIED)

### t02 `Ferry Terminal: patrol.`

1. **step**: ADD task patrol @ S-FERRY-TERMINAL
2. **gold request**: op=ADD resolution=VALID tasks=T-1:patrol@S-FERRY-TERMINAL:pNone
3. **expected**: v1->v2 VALID/COMMITTED diff +T-1
4. **realization**: `add.ellip.1` (elliptical, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID tasks=T-1:patrol@S-FERRY-TERMINAL:pNone
6. **replayed**: VALID/COMMITTED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): ParserError: no grammar rule matches 'Ferry Terminal: patrol'

### t03 `Please survey Sector 28 as backup.`

1. **step**: ADD task survey @ Z-28 (declares Z-28) role=backup
2. **gold request**: op=ADD resolution=VALID entities=Z-28 tasks=T-2:survey@Z-28:pNone
3. **expected**: v2->v3 VALID/COMMITTED diff +T-2,Z-28
4. **realization**: `add.direct.2` (direct, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-28 tasks=T-2:survey@Z-28:pNone
6. **replayed**: VALID/COMMITTED v3
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

### t04 `Also, enter Route Amber (also known as the amber corridor).`

1. **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
2. **gold request**: op=ADD resolution=VALID entities=R-AMBER tasks=T-3:traverse@R-AMBER:pNone
3. **expected**: v3->v4 VALID/COMMITTED diff +T-3,R-AMBER
4. **realization**: `add.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=R-AMBER tasks=T-3:traverse@R-AMBER:pNone
6. **replayed**: VALID/COMMITTED v4
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

### t05 `Make the amber corridor the top priority now.`

1. **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
2. **gold request**: op=MODIFY resolution=VALID changes=T-3:{'priority': 1, 'clear': ()}
3. **expected**: v4->v5 VALID/COMMITTED diff ~T-3(priority: None->1)
4. **realization**: `prio.ref.1` (reference, core/core)
5. **resolver (from gold raw turn)**: op=MODIFY resolution=VALID changes=T-3:{'priority': 1, 'clear': ()}
6. **replayed**: VALID/COMMITTED v5
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (NEEDS_CLARIFICATION/NOT_APPLIED)

## D00056 — spatial (dev, seed 178554966489503)

### t01 `Zone N: monitor.`

1. **step**: ADD task monitor @ Z-N (declares Z-N)
2. **gold request**: op=ADD resolution=VALID entities=Z-N tasks=T-1:monitor@Z-N:pNone
3. **expected**: v0->v1 VALID/COMMITTED diff +T-1,Z-N
4. **realization**: `add.ellip.1` (elliptical, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-N tasks=T-1:monitor@Z-N:pNone
6. **replayed**: VALID/COMMITTED v1
7. **equality**: request EQUAL, state EQUAL; text replay (rules): ParserError: no grammar rule matches 'Zone N: monitor'

### t02 `Log a new zone: Zone K (also known as sector kilo).`

1. **step**: DECLARE entity Z-K (zone)
2. **gold request**: op=ADD resolution=VALID entities=Z-K
3. **expected**: v1->v2 VALID/COMMITTED diff +Z-K
4. **realization**: `decl.conv.3` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=Z-K
6. **replayed**: VALID/COMMITTED v2
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (UNSUPPORTED_REQUEST/NOT_APPLIED)

### t03 `Zone N is inside Zone K.`

1. **step**: ADD relation Z-N inside Z-K
2. **gold request**: op=ADD resolution=VALID relations=Z-N inside Z-K
3. **expected**: v2->v3 VALID/COMMITTED diff +relation:Z-N:inside:Z-K
4. **realization**: `rel.direct.1` (direct, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID relations=Z-N inside Z-K
6. **replayed**: VALID/COMMITTED v3
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (UNSUPPORTED_REQUEST/NOT_APPLIED)

### t04 `Important: do not enter Zone K.`

1. **step**: ADD constraint avoid_zone @ Z-K
2. **gold request**: op=ADD resolution=VALID constraints=avoid_zone@Z-K
3. **expected**: v3->v3 INVALID_REQUEST/NOT_APPLIED diff (none)
4. **realization**: `con.conv.1` (conversational, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID constraints=avoid_zone@Z-K
6. **replayed**: INVALID_REQUEST/NOT_APPLIED v3
7. **equality**: request EQUAL, state EQUAL; text replay (rules): DIFFERS (VALID/COMMITTED)

### t05 `Patrol River Bridge.`

1. **step**: ADD task patrol @ S-RIVER (declares S-RIVER)
2. **gold request**: op=ADD resolution=VALID entities=S-RIVER tasks=T-2:patrol@S-RIVER:pNone
3. **expected**: v3->v4 VALID/COMMITTED diff +T-2,S-RIVER
4. **realization**: `add.direct.1` (direct, core/core)
5. **resolver (from gold raw turn)**: op=ADD resolution=VALID entities=S-RIVER tasks=T-2:patrol@S-RIVER:pNone
6. **replayed**: VALID/COMMITTED v4
7. **equality**: request EQUAL, state EQUAL; text replay (rules): agree (VALID/COMMITTED)

