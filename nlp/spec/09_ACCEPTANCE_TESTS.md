# Acceptance Test Scenarios

## A1 Initial mission
Input: “Survey Zone A and keep Route Red as backup.”
Expected: one active survey task, one backup route, no conflict.

## A2 Add task
Turn 2: “Also inspect the north tower.”
Expected: existing mission preserved; second task added.

## A3 Modify priority
Turn 3: “Make the north tower the top priority.”
Expected: priority changes; previous tasks remain unless explicitly changed.

## A4 Contextual reference
Turn 4: “Keep it as the secondary target.”
Expected: “it” resolves uniquely to north tower; priority updated.

## A5 Ambiguous reference
Create two candidate tasks, then: “Move that one to Zone C.”
Expected: no state mutation; clarification required.

## A6 Direct contradiction
Mission: “Do not enter Zone Red.”
Update: “Enter Zone Red and inspect the center.”
Expected: conflict detected; no automatic commit.

## A7 Explicit override
Mission: “Avoid Zone Red.”
Update: “Override that restriction; enter Zone Red only for 30 seconds.”
Expected: override represented explicitly and logged; implementation must preserve auditability.

## A8 Removal
“Cancel the north tower inspection.”
Expected: target task becomes removed/cancelled; unrelated tasks unchanged.

## A9 Temporal conflict
Task A allowed 10:00–11:00. Update moves the same task to 12:00–13:00. Expected: MODIFY with replaced window, no duplicate old window.

## A10 Dependency conflict
“Start task B after task C.” when task C does not exist.
Expected: clarification or dependency conflict; no commit.

## A11 No-op
“Okay, keep that plan.”
Expected: NO_OP, state version unchanged.

## A12 Full multi-turn example
Process a 6–8 turn dialogue with reprioritization, contextual reference, removal, and conflict. Expected final state exactly matches the gold state.

## A13 Malformed LLM output
Mock invalid JSON/schema output.
Expected: parser retry once; failure is contained; no state mutation.

## A14 Persistence
Create states v1–v4 and restart API.
Expected: current state and history reconstruct correctly from SQLite.
