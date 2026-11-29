# Demo scenarios (interpreter: `rules`)


## Scenario 1 ADD

**Instruction:** `Survey Zone A.`  
- interpretation: `[{"action": "survey", "target": {"text": "Zone A", "kind_hint": "zone", "declared": true}}]`
- resolved ids: `['T-1']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v0 → v1 · status `COMMITTED`
- diff: `{"version_before": 0, "version_after": 1, "added": ["T-1", "Z-A"]}`
- **response:** Applied: added T-1; added Z-A. Mission state is now v1.


## Scenario 2 MODIFY

**Instruction:** `Survey Zone A.`  
- interpretation: `[{"action": "survey", "target": {"text": "Zone A", "kind_hint": "zone", "declared": true}}]`
- resolved ids: `['T-1']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v0 → v1 · status `COMMITTED`
- diff: `{"version_before": 0, "version_after": 1, "added": ["T-1", "Z-A"]}`
- **response:** Applied: added T-1; added Z-A. Mission state is now v1.

**Instruction:** `Patrol Zone B.`  
- interpretation: `[{"action": "patrol", "target": {"text": "Zone B", "kind_hint": "zone", "declared": true}}]`
- resolved ids: `['T-2']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v1 → v2 · status `COMMITTED`
- diff: `{"version_before": 1, "version_after": 2, "added": ["T-2", "Z-B"]}`
- **response:** Applied: added T-2; added Z-B. Mission state is now v2.

**Instruction:** `Make that the highest priority.`  
- interpretation: `[{"action": "make", "reference": "that", "priority": "the highest priority"}]`
- resolved ids: `['T-2']`
- operation: `MODIFY` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v2 → v3 · status `COMMITTED`
- diff: `{"version_before": 2, "version_after": 3, "changed": [{"object_id": "T-2", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 1}]}]}`
- **response:** Applied: changed T-2 (priority). Mission state is now v3.


## Scenario 3 Contextual reference

**Instruction:** `Survey Zone A.`  
- interpretation: `[{"action": "survey", "target": {"text": "Zone A", "kind_hint": "zone", "declared": true}}]`
- resolved ids: `['T-1']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v0 → v1 · status `COMMITTED`
- diff: `{"version_before": 0, "version_after": 1, "added": ["T-1", "Z-A"]}`
- **response:** Applied: added T-1; added Z-A. Mission state is now v1.

**Instruction:** `Patrol Zone B.`  
- interpretation: `[{"action": "patrol", "target": {"text": "Zone B", "kind_hint": "zone", "declared": true}}]`
- resolved ids: `['T-2']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v1 → v2 · status `COMMITTED`
- diff: `{"version_before": 1, "version_after": 2, "added": ["T-2", "Z-B"]}`
- **response:** Applied: added T-2; added Z-B. Mission state is now v2.

**Instruction:** `Move that one to Zone A.`  
- interpretation: `[{"action": "move", "target": {"text": "Zone A", "kind_hint": "zone"}, "reference": "that one"}]`
- resolved ids: `['T-2', 'Z-A']`
- operation: `MODIFY` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v2 → v3 · status `COMMITTED`
- diff: `{"version_before": 2, "version_after": 3, "changed": [{"object_id": "T-2", "collection": "tasks", "changes": [{"path": "target", "before": "Z-B", "after": "Z-A"}]}]}`
- **response:** Applied: changed T-2 (target). Mission state is now v3.


## Scenario 4 Ambiguity

**Instruction:** `Survey Zone A and patrol Zone B.`  
- interpretation: `[{"action": "survey", "target": {"text": "Zone A", "kind_hint": "zone", "declared": true}}, {"action": "patrol", "target": {"text": "Zone B", "kind_hint": "zone", "declared": true}}]`
- resolved ids: `['T-1', 'T-2']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v0 → v1 · status `COMMITTED`
- diff: `{"version_before": 0, "version_after": 1, "added": ["T-1", "T-2", "Z-A", "Z-B"]}`
- **response:** Applied: added T-1; added T-2; added Z-A; added Z-B. Mission state is now v1.

**Instruction:** `Move that one to Zone C.`  
- interpretation: `[{"action": "move", "target": {"text": "Zone C", "kind_hint": "zone", "declared": true}, "reference": "that one"}]`
- resolved ids: `[]`
- operation: `MODIFY` · validation: `NEEDS_CLARIFICATION` · conflicts: `['reference_conflict']`
- transition: `NOT_APPLIED` · state v1 → v1 · status `NEEDS_CLARIFICATION`
- diff: `{"version_before": 1, "version_after": 1}`
- **response:** Which task do you mean by 'that one': the survey of Zone A [T-1] or the patrol of Zone B [T-2]? Mission state is unchanged.

**Instruction:** `The patrol.`  
- interpretation: `[{"reference": "The patrol"}]`
- resolved ids: `['T-2']`
- operation: `MODIFY` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v1 → v2 · status `COMMITTED`
- diff: `{"version_before": 1, "version_after": 2, "added": ["Z-C"], "changed": [{"object_id": "T-2", "collection": "tasks", "changes": [{"path": "target", "before": "Z-B", "after": "Z-C"}]}]}`
- **response:** Applied: added Z-C; changed T-2 (target). Mission state is now v2.


## Scenario 5 Conflict

**Instruction:** `Do not enter Zone Red.`  
- interpretation: `[{"target": {"text": "Zone Red", "kind_hint": "zone", "declared": true}, "constraint": "do not enter", "negated": true}]`
- resolved ids: `['C-1']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v0 → v1 · status `COMMITTED`
- diff: `{"version_before": 0, "version_after": 1, "added": ["C-1", "Z-RED"]}`
- **response:** Applied: added C-1; added Z-RED. Mission state is now v1.

**Instruction:** `Enter Zone Red.`  
- interpretation: `[{"action": "enter", "target": {"text": "Zone Red", "kind_hint": "zone"}}]`
- resolved ids: `['Z-RED', 'T-1']`
- operation: `ADD` · validation: `INVALID_REQUEST` · conflicts: `['constraint_conflict']`
- transition: `NOT_APPLIED` · state v1 → v1 · status `REJECTED_CONFLICT`
- diff: `{"version_before": 1, "version_after": 1}`
- **response:** Rejected - constraint_conflict: task 'T-1' (traverse) enters 'Z-RED' while avoid_zone constraint 'C-1' is active and not overridden. Mission state is unchanged.


## Scenario 6 REMOVE

**Instruction:** `Survey Zone A.`  
- interpretation: `[{"action": "survey", "target": {"text": "Zone A", "kind_hint": "zone", "declared": true}}]`
- resolved ids: `['T-1']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v0 → v1 · status `COMMITTED`
- diff: `{"version_before": 0, "version_after": 1, "added": ["T-1", "Z-A"]}`
- **response:** Applied: added T-1; added Z-A. Mission state is now v1.

**Instruction:** `Patrol Zone B.`  
- interpretation: `[{"action": "patrol", "target": {"text": "Zone B", "kind_hint": "zone", "declared": true}}]`
- resolved ids: `['T-2']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v1 → v2 · status `COMMITTED`
- diff: `{"version_before": 1, "version_after": 2, "added": ["T-2", "Z-B"]}`
- **response:** Applied: added T-2; added Z-B. Mission state is now v2.

**Instruction:** `Cancel the survey.`  
- interpretation: `[{"action": "cancel", "reference": "the survey"}]`
- resolved ids: `['T-1']`
- operation: `REMOVE` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v2 → v3 · status `COMMITTED`
- diff: `{"version_before": 2, "version_after": 3, "changed": [{"object_id": "T-1", "collection": "tasks", "changes": [{"path": "status", "before": "active", "after": "cancelled"}]}]}`
- **response:** Applied: changed T-1 (status). Mission state is now v3.


## Scenario 7 OVERRIDE

**Instruction:** `Do not enter Zone Red.`  
- interpretation: `[{"target": {"text": "Zone Red", "kind_hint": "zone", "declared": true}, "constraint": "do not enter", "negated": true}]`
- resolved ids: `['C-1']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v0 → v1 · status `COMMITTED`
- diff: `{"version_before": 0, "version_after": 1, "added": ["C-1", "Z-RED"]}`
- **response:** Applied: added C-1; added Z-RED. Mission state is now v1.

**Instruction:** `Enter Zone Red.`  
- interpretation: `[{"action": "enter", "target": {"text": "Zone Red", "kind_hint": "zone"}}]`
- resolved ids: `['Z-RED', 'T-1']`
- operation: `ADD` · validation: `INVALID_REQUEST` · conflicts: `['constraint_conflict']`
- transition: `NOT_APPLIED` · state v1 → v1 · status `REJECTED_CONFLICT`
- diff: `{"version_before": 1, "version_after": 1}`
- **response:** Rejected - constraint_conflict: task 'T-1' (traverse) enters 'Z-RED' while avoid_zone constraint 'C-1' is active and not overridden. Mission state is unchanged.

**Instruction:** `Override that restriction.`  
- interpretation: `[{"action": "override", "reference": "that restriction", "precedence": "override"}]`
- resolved ids: `['C-1']`
- operation: `OVERRIDE` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v1 → v2 · status `COMMITTED`
- diff: `{"version_before": 1, "version_after": 2, "changed": [{"object_id": "C-1", "collection": "constraints", "changes": [{"path": "status", "before": "active", "after": "overridden"}]}]}`
- **response:** Applied: changed C-1 (status). Mission state is now v2.

**Instruction:** `Enter Zone Red.`  
- interpretation: `[{"action": "enter", "target": {"text": "Zone Red", "kind_hint": "zone"}}]`
- resolved ids: `['Z-RED', 'T-1']`
- operation: `ADD` · validation: `VALID` · conflicts: `[]`
- transition: `COMMITTED` · state v2 → v3 · status `COMMITTED`
- diff: `{"version_before": 2, "version_after": 3, "added": ["T-1"]}`
- **response:** Applied: added T-1. Mission state is now v3.


## Scenario 8 Unsupported

**Instruction:** `Deploy the ground robots to Zone A.`  
- interpretation: `[{"action": "deploy the ground robots to", "target": {"text": "Zone A", "kind_hint": "zone", "declared": true}}]`
- resolved ids: `[]`
- operation: `ADD` · validation: `UNSUPPORTED_REQUEST` · conflicts: `[]`
- transition: `NOT_APPLIED` · state v0 → v0 · status `UNSUPPORTED`
- diff: `{"version_before": 0, "version_after": 0}`
- **response:** Not supported: deploy the ground robots to. It is outside the mission ontology; mission state is unchanged.

