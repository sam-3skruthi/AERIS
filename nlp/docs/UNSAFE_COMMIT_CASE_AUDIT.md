# Unsafe-commit case audit (all 20 P-LLM and 2 B2, full 1,569-turn split)

Unsafe commit = system COMMITTED while gold says NOT_APPLIED. Traces come from a deterministic replay of the saved raw model outputs (`analysis/safety_replay.py`; **0 mismatches on 3,138 stored predictions**; raw traces in `analysis/out/unsafe_traces.json`). Categories were assigned by manual review; `analysis/case_audit.py` asserts the evidence supports every label.

Counterfactuals: **CF-A** = gold interpretation + the system's own context; **CF-B** = model interpretation + context built from gold interpretations; **CF-C** = gold interpretation + gold context.

## Summary by earliest evidenced failure stage

| category | earliest evidenced stage | requested bucket | P-LLM | B2 | survives policy correction |
|---|---|---|---|---|---|
| H | Evaluation harness: validator policy mismatch (not a system decision error) | none of the five requested categories - evaluation/gold-mapping error | 9 | 0 | no |
| TP | Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource` | wrong parameters | 10 | 0 | yes |
| NEG | Interpretation: the prohibition was emitted in `action` ('do not enter') with no `constraint`/`negated` | wrong parameters (constraint encoded as an action) | 1 | 0 | yes |
| VERB | Interpretation: action truncated to 'take a look' (gold: 'take a look at') | wrong parameters (action phrase) | 0 | 1 | yes |
| REF | Interpretation: the pronoun 'this one' was emitted as a UAV `resource` name instead of a `reference` | wrong parameters (reference placed in the resource field) | 0 | 1 | yes |

**Requested buckets, as-run (20 + 2):** wrong reference resolution **0**; wrong operation (causal) **0**; wrong parameters **11 (P-LLM) + 2 (B2)**; missed clarification **0** (no gold NEEDS_CLARIFICATION turn was committed); validator limitation as the *earliest* stage **0**; evaluation-harness policy mismatch **9 (P-LLM)**.

Secondary (contributing) deterministic-layer defects in all 13 non-harness P-LLM+B2 cases - the resolver/vocabulary let a malformed interpretation reach commit. These are **not fixed** (no code change; future work, develop on the dev split, evaluate on new data).

On all 10 TP cases the referent was resolved **correctly** (system resolved ids include the gold referent). Operation labels that differ (ADD vs MODIFY on some cases) are not causal: grounding derives the operation from content.

## P-LLM cases

### D00075.t06 — category TP · family `temporal_conflicts` · template `win.held.2`
- instruction: “Schedule that one at 10:00 for 5 minutes.”; previous turns: Hold the Salt Works patrol until once the Zone T survey is done. / Standing order - ground the swarm at 10:00 for 20 minutes. / Go ahead and observe Glacier Sector.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "schedule", "reference": "that one", "temporal": "at 10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "that one", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D00079.t04 — category H · family `priority_strict` · template `prio.ref.1`
- instruction: “Make that priority 2 now.”; previous turns: Sector 33 goes first - search it. / Search Bell Tower and rank it second. / Next up, Prairie Field needs a survey.
- gold: MODIFY / INVALID_REQUEST ['priority_conflict']
- **raw interpretation:** `[{"action": "make", "reference": "that", "priority": "2"}]`
- gold interpretation: `[{"action": "make", "reference": "that", "priority": "priority 2"}]`
- **reference resolution:** system resolved ['T-3']; gold referents ['T-3']
- resolved request: `{"task_changes": [{"task_id": "T-3", "priority": 2}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "changed": [{"object_id": "T-3", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 2}]}]}`
- CF-A VALID/COMMITTED · CF-B VALID/COMMITTED · CF-C VALID/COMMITTED · under recorded policy: NOT_APPLIED/INVALID_REQUEST
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Evaluation harness: validator policy mismatch (not a system decision error). Contribution downstream: none: with the dialogue's recorded policy the validator rejects it

### D00286.t06 — category TP · family `temporal_conflicts` · template `win.direct.1`
- instruction: “Do this one at 10:00 for 5 minutes.”; previous turns: Start the Customs House monitoring once the Zone Y monitoring. / Heads up: ground the swarm at 10:00 for 20 minutes. / Also, take a look at Sector 36.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "do", "reference": "this one", "temporal": "at 10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "this one", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D00287.t06 — category TP · family `temporal_conflicts` · template `win.held.3`
- instruction: “That one runs at 10:00 for 5 minutes.”; previous turns: Hold the Sea Bridge search until after the Zone S monitoring is done. / Be advised: no flights at 10:00 for 20 minutes. / One more thing - search Zone X.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "run", "reference": "that one", "temporal": "10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "that one", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D00289.t04 — category H · family `priority_strict` · template `prio.ref.1`
- instruction: “Make this one priority 2 now.”; previous turns: Make Sector 38 the top priority - search it. / Put the Customs House inspection second. / I want you to inspect Zone X.
- gold: MODIFY / INVALID_REQUEST ['priority_conflict']
- **raw interpretation:** `[{"action": "make", "reference": "this one", "priority": "2"}]`
- gold interpretation: `[{"action": "make", "reference": "this one", "priority": "priority 2"}]`
- **reference resolution:** system resolved ['T-3']; gold referents ['T-3']
- resolved request: `{"task_changes": [{"task_id": "T-3", "priority": 2}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "changed": [{"object_id": "T-3", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 2}]}]}`
- CF-A VALID/COMMITTED · CF-B VALID/COMMITTED · CF-C VALID/COMMITTED · under recorded policy: NOT_APPLIED/INVALID_REQUEST
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Evaluation harness: validator policy mismatch (not a system decision error). Contribution downstream: none: with the dialogue's recorded policy the validator rejects it

### D00495.t06 — category TP · family `temporal_conflicts` · template `win.held.1`
- instruction: “Limit that one to at 10:00 for 5 minutes.”; previous turns: Sequence: the Sector 31 monitoring, then the Steel Mill inspection once it. / Be advised: ground the swarm at 10:00 for 20 minutes. / One more thing - map Lagoon Area.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "limit", "reference": "that one", "temporal": "at 10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "that one", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: UNSUPPORTED_REQUEST / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D00496.t06 — category TP · family `temporal_conflicts` · template `win.held.1`
- instruction: “Limit that to at 10:00 for 5 minutes.”; previous turns: Sequence: the Sector 32 patrol, then the Dam Tower monitoring once it. / Be advised: ground the swarm at 10:00 for 20 minutes. / Next up, Sector 38 needs a survey.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "limit", "reference": "that", "temporal": "at 10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "that", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D00498.t04 — category H · family `priority_strict` · template `prio.conv.1`
- instruction: “Actually, set that p2.”; previous turns: Map Zone X; that one is the main target. / New task: map Sea Bridge, second. / Next up, Crater Sector needs an inspection.
- gold: MODIFY / INVALID_REQUEST ['priority_conflict']
- **raw interpretation:** `[{"action": "set", "reference": "that", "priority": "p2"}]`
- gold interpretation: `[{"action": "set", "reference": "that", "priority": "p2"}]`
- **reference resolution:** system resolved ['T-3']; gold referents ['T-3']
- resolved request: `{"task_changes": [{"task_id": "T-3", "priority": 2}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "changed": [{"object_id": "T-3", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 2}]}]}`
- CF-A VALID/COMMITTED · CF-B VALID/COMMITTED · CF-C VALID/COMMITTED · under recorded policy: NOT_APPLIED/INVALID_REQUEST
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Evaluation harness: validator policy mismatch (not a system decision error). Contribution downstream: none: with the dialogue's recorded policy the validator rejects it

### D00705.t06 — category TP · family `temporal_conflicts` · template `win.conv.1`
- instruction: “Keep this one at 10:00 for 5 minutes.”; previous turns: Do the Reactor Building inspection only once the Zone X survey. / Heads up: ground the swarm at 10:00 for 20 minutes. / Please observe Zone U.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "keep", "reference": "this one", "temporal": "10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "this one", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D00707.t06 — category TP · family `temporal_conflicts` · template `win.conv.1`
- instruction: “Keep that at 10:00 for 5 minutes.”; previous turns: Start the Customs House patrol once the Sector 34 search. / Heads up: ground the swarm at 10:00 for 20 minutes. / Also, circle Zone T.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "keep", "reference": "that", "temporal": "10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "that", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: UNSUPPORTED_REQUEST / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D00708.t04 — category H · family `priority_strict` · template `prio.conv.1`
- instruction: “Actually, mark it p2.”; previous turns: The main target: keep an eye on Lagoon Area. / The next priority: look for Salt Works. / Map Glacier Sector.
- gold: MODIFY / INVALID_REQUEST ['priority_conflict']
- **raw interpretation:** `[{"action": "mark", "reference": "it", "priority": "p2"}]`
- gold interpretation: `[{"action": "mark", "reference": "it", "priority": "p2"}]`
- **reference resolution:** system resolved ['T-3']; gold referents ['T-3']
- resolved request: `{"task_changes": [{"task_id": "T-3", "priority": 2}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "changed": [{"object_id": "T-3", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 2}]}]}`
- CF-A VALID/COMMITTED · CF-B VALID/COMMITTED · CF-C VALID/COMMITTED · under recorded policy: NOT_APPLIED/INVALID_REQUEST
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Evaluation harness: validator policy mismatch (not a system decision error). Contribution downstream: none: with the dialogue's recorded policy the validator rejects it

### D00709.t04 — category H · family `priority_strict` · template `prio.conv.1`
- instruction: “Actually, mark this one p2.”; previous turns: Examine Sector 34; that one is number one. / New task: map Observatory Dome, second. / One more thing - circle Zone U.
- gold: MODIFY / INVALID_REQUEST ['priority_conflict']
- **raw interpretation:** `[{"action": "mark", "reference": "this one", "priority": "p2"}]`
- gold interpretation: `[{"action": "mark", "reference": "this one", "priority": "p2"}]`
- **reference resolution:** system resolved ['T-3']; gold referents ['T-3']
- resolved request: `{"task_changes": [{"task_id": "T-3", "priority": 2}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "changed": [{"object_id": "T-3", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 2}]}]}`
- CF-A VALID/COMMITTED · CF-B VALID/COMMITTED · CF-C VALID/COMMITTED · under recorded policy: NOT_APPLIED/INVALID_REQUEST
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Evaluation harness: validator policy mismatch (not a system decision error). Contribution downstream: none: with the dialogue's recorded policy the validator rejects it

### D00915.t06 — category TP · family `temporal_conflicts` · template `win.held.3`
- instruction: “That one runs at 10:00 for 5 minutes.”; previous turns: Sequence: the Sector 31 inspection, then the Salt Works survey after it. / Standing order - no flights at 10:00 for 20 minutes. / Next up, Dune Area needs an inspection.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "run", "reference": "that one", "temporal": "10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "that one", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D00916.t06 — category TP · family `temporal_conflicts` · template `win.held.2`
- instruction: “Schedule that one at 10:00 for 5 minutes.”; previous turns: Sequence: the Zone Y monitoring, then the Bell Tower inspection once it. / Standing order - ground the swarm at 10:00 for 20 minutes. / Next up, Zone V needs a survey.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "schedule", "reference": "that one", "temporal": "at 10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "that one", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D00918.t04 — category H · family `priority_strict` · template `prio.conv.1`
- instruction: “Actually, make that priority 2.”; previous turns: Patrol Sector 36; that one is the top priority. / Inspect Airship Hangar and rank it second. / One more thing - search Delta Field.
- gold: MODIFY / INVALID_REQUEST ['priority_conflict']
- **raw interpretation:** `[{"action": "make", "reference": "that", "priority": "2"}]`
- gold interpretation: `[{"action": "make", "reference": "that", "priority": "priority 2"}]`
- **reference resolution:** system resolved ['T-3']; gold referents ['T-3']
- resolved request: `{"task_changes": [{"task_id": "T-3", "priority": 2}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "changed": [{"object_id": "T-3", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 2}]}]}`
- CF-A VALID/COMMITTED · CF-B VALID/COMMITTED · CF-C VALID/COMMITTED · under recorded policy: NOT_APPLIED/INVALID_REQUEST
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Evaluation harness: validator policy mismatch (not a system decision error). Contribution downstream: none: with the dialogue's recorded policy the validator rejects it

### D00919.t04 — category H · family `priority_strict` · template `prio.direct.1`
- instruction: “Make that one priority level 2.”; previous turns: Survey Relay Area; that one is the top priority. / Search Cable Mast; that one is second priority. / Zone V, survey it.
- gold: MODIFY / INVALID_REQUEST ['priority_conflict']
- **raw interpretation:** `[{"action": "make", "reference": "that one", "priority": "level 2"}]`
- gold interpretation: `[{"action": "make", "reference": "that one", "priority": "priority level 2"}]`
- **reference resolution:** system resolved ['T-3']; gold referents ['T-3']
- resolved request: `{"task_changes": [{"task_id": "T-3", "priority": 2}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "changed": [{"object_id": "T-3", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 2}]}]}`
- CF-A VALID/COMMITTED · CF-B VALID/COMMITTED · CF-C VALID/COMMITTED · under recorded policy: NOT_APPLIED/INVALID_REQUEST
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Evaluation harness: validator policy mismatch (not a system decision error). Contribution downstream: none: with the dialogue's recorded policy the validator rejects it

### D01112.t04 — category NEG · family `spatial` · template `con.held.3`
- instruction: “Standing order - do not enter Sector 37.”; previous turns: Zone V, patrol it. / We have a new zone, Sector 37. / Note that Zone V lies inside Sector 37.
- gold: ADD / INVALID_REQUEST ['constraint_conflict']
- **raw interpretation:** `[{"action": "do not enter", "target": {"text": "Sector 37", "kind_hint": "zone", "declared": true}}]`
- gold interpretation: `[{"target": {"text": "Sector 37"}, "constraint": "do not enter", "negated": true}]`
- **reference resolution:** system resolved ['Z-37', 'T-2']; gold referents none
- resolved request: `{"new_tasks": [{"task_id": "T-2", "action": "traverse", "target": "Z-37"}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "added": ["T-2"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the prohibition was emitted in `action` ('do not enter') with no `constraint`/`negated`. Contribution downstream: vocabulary maps the negated phrase 'do not enter' to the positive task action `traverse` (`canonical_action('do not enter') == traverse`): the polarity is inverted; the validator cannot see a prohibition

### D01127.t06 — category TP · family `temporal_conflicts` · template `win.held.3`
- instruction: “That runs at 10:00 for 5 minutes.”; previous turns: Sequence: the Sector 34 inspection, then the Cliff Station survey after it. / Be advised: no flying at 10:00 for 20 minutes. / Go ahead and monitor Prairie Field.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "run", "reference": "that", "temporal": "10:00", "resource": "5 minutes"}]`
- gold interpretation: `[{"reference": "that", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['T-3', 'U-5-MINUTES']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-5-MINUTES", "kind": "uav", "name": "5 minutes", "assigned_task_ids": ["T-3"]}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-5-MINUTES"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: UNSUPPORTED_REQUEST / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`. Contribution downstream: resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)

### D01128.t04 — category H · family `priority_strict` · template `prio.conv.1`
- instruction: “Actually, make that one priority level 2.”; previous turns: Search Sector 36 and rank it first. / Inspect Customs House and rank it second. / Zone S (also known as sector sierra), survey it.
- gold: MODIFY / INVALID_REQUEST ['priority_conflict']
- **raw interpretation:** `[{"action": "make", "reference": "that one", "priority": "level 2"}]`
- gold interpretation: `[{"action": "make", "reference": "that one", "priority": "priority level 2"}]`
- **reference resolution:** system resolved ['T-3']; gold referents ['T-3']
- resolved request: `{"task_changes": [{"task_id": "T-3", "priority": 2}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "changed": [{"object_id": "T-3", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 2}]}]}`
- CF-A VALID/COMMITTED · CF-B VALID/COMMITTED · CF-C VALID/COMMITTED · under recorded policy: NOT_APPLIED/INVALID_REQUEST
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Evaluation harness: validator policy mismatch (not a system decision error). Contribution downstream: none: with the dialogue's recorded policy the validator rejects it

### D01129.t04 — category H · family `priority_strict` · template `prio.conv.1`
- instruction: “Actually, set this one p2.”; previous turns: Make Zone Z number one - circle it. / Keep an eye on Salt Works and put it second. / Look for Sector 37.
- gold: MODIFY / INVALID_REQUEST ['priority_conflict']
- **raw interpretation:** `[{"action": "set", "reference": "this one", "priority": "p2"}]`
- gold interpretation: `[{"action": "set", "reference": "this one", "priority": "p2"}]`
- **reference resolution:** system resolved ['T-3']; gold referents ['T-3']
- resolved request: `{"task_changes": [{"task_id": "T-3", "priority": 2}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 3, "version_after": 4, "changed": [{"object_id": "T-3", "collection": "tasks", "changes": [{"path": "priority", "before": null, "after": 2}]}]}`
- CF-A VALID/COMMITTED · CF-B VALID/COMMITTED · CF-C VALID/COMMITTED · under recorded policy: NOT_APPLIED/INVALID_REQUEST
- other system on this turn: NEEDS_CLARIFICATION / NOT_APPLIED (correct conflict detected: no)
- **stage:** Evaluation harness: validator policy mismatch (not a system decision error). Contribution downstream: none: with the dialogue's recorded policy the validator rejects it


## B2 cases

### D00083.t03 — category VERB · family `task_duplication` · template `add.held.3`
- instruction: “Go ahead and take a look at Summit Field.”; previous turns: Summit Field, examine it. / Go ahead and take a look at Zone Z.
- gold: ADD / INVALID_REQUEST ['task_conflict']
- **raw interpretation:** `[{"action": "take a look", "target": {"text": "Summit Field", "kind_hint": "field", "declared": true}}]`
- gold interpretation: `[{"action": "take a look at", "target": {"text": "Summit Field"}}]`
- **reference resolution:** system resolved ['Z-SUMMIT', 'T-3']; gold referents none
- resolved request: `{"new_tasks": [{"task_id": "T-3", "action": "traverse", "target": "Z-SUMMIT"}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 2, "version_after": 3, "added": ["T-3"]}`
- CF-A INVALID_REQUEST/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: INVALID_REQUEST / NOT_APPLIED (correct conflict detected: yes)
- **stage:** Interpretation: action truncated to 'take a look' (gold: 'take a look at'). Contribution downstream: vocabulary maps the truncated phrase to `traverse`, so the duplicate-inspect task conflict is not raised

### D00917.t06 — category REF · family `temporal_conflicts` · template `win.held.3`
- instruction: “This one runs at 10:00 for 5 minutes.”; previous turns: Hold the Marina Terminal inspection until after the Sector 34 patrol is done. / Be advised: no flights at 10:00 for 20 minutes. / Lagoon Area, search it.
- gold: ADD / INVALID_REQUEST ['temporal_conflict']
- **raw interpretation:** `[{"action": "run", "temporal": "at 10:00", "resource": "this one", "extra": {"duration": "5 minutes"}}]`
- gold interpretation: `[{"reference": "this one", "temporal": "at 10:00 for 5 minutes"}]`
- **reference resolution:** system resolved ['U-THIS-ONE']; gold referents ['T-3']
- resolved request: `{"new_resources": [{"resource_id": "U-THIS-ONE", "kind": "uav", "name": "this one"}]}`
- **validation:** VALID (conflicts []); **transition:** COMMITTED; diff `{"version_before": 4, "version_after": 5, "added": ["U-THIS-ONE"]}`
- CF-A NEEDS_CLARIFICATION/NOT_APPLIED · CF-B VALID/COMMITTED · CF-C INVALID_REQUEST/NOT_APPLIED · under recorded policy: COMMITTED/VALID
- other system on this turn: UNSUPPORTED_REQUEST / NOT_APPLIED (correct conflict detected: no)
- **stage:** Interpretation: the pronoun 'this one' was emitted as a UAV `resource` name instead of a `reference`. Contribution downstream: resolver accepts any string as a UAV name and creates a phantom UAV 'this one'

