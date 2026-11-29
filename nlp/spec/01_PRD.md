# Product Requirements Document (PRD)

## 1. Product name

**MissionState-NLP**

## 2. Product statement

MissionState-NLP converts natural-language UAV mission instructions and multi-turn updates into an explicit, versioned mission state. It uses an LLM for semantic parsing, deterministic logic for state transitions and conflict checks, and returns either a validated mission update or a clarification request.

## 3. Problem

UAV mission instructions are not always one-shot commands. Operators can change objectives, priorities, locations, constraints, timing, or fallback behavior while a mission is being planned or executed. A stateless parser can interpret the latest sentence but lose the relationship between that sentence and the existing mission.

## 4. Target users

Primary: student/research developer demonstrating an NLP research prototype.

Secondary: future swarm-planning/robotics module that consumes the structured mission state.

## 5. In scope

- Multi-turn text conversation.
- UAV mission schema.
- Intent extraction.
- Entity extraction.
- Spatial/temporal/priority/constraint extraction.
- Coreference/context resolution.
- Typed update operations.
- Mission-state versioning.
- Conflict and ambiguity detection.
- Clarification generation.
- State diff/history.
- Baseline comparisons.
- Evaluation harness.
- Simple web demo.
- API for downstream integration.

## 6. Out of scope

- Camera input.
- VLM/VLA inference.
- Autonomous flight.
- ROS integration.
- MAVLink/PX4/ArduPilot.
- Real swarm communication.
- MARL/task allocation.
- Edge offloading.
- Real-time safety certification.

## 7. User flow

1. User starts a mission session.
2. User gives a natural-language mission instruction.
3. System parses the utterance into a structured turn representation.
4. System resolves references using current mission context.
5. System proposes an update operation.
6. Deterministic engine computes the candidate next state.
7. Validator checks constraints and conflicts.
8. If valid, system commits a new state version.
9. If ambiguous/conflicting, system does not silently apply the change; it returns the issue and a clarification question.
10. UI/API exposes the current state and change history.

## 8. Functional requirements

### FR-01 Session management

Create, reset, load, and inspect a mission session.

### FR-02 Mission initialization

Create an initial mission state from a natural-language instruction.

### FR-03 Turn parsing

Extract:
- intent
- action/task
- entities
- spatial references
- temporal references
- priorities
- constraints
- dependencies
- operation type

### FR-04 Context resolution

Resolve expressions such as:
- “that zone”
- “the earlier route”
- “make Zone A secondary”
- “keep it as backup”
- “cancel the previous survey”

### FR-05 State update

Support ADD, MODIFY, REMOVE, OVERRIDE, CLARIFY and NO_OP.

### FR-06 Conflict detection

Detect at minimum direct, priority, temporal, spatial, dependency, capability/resource, ambiguity, and missing-information conflicts.

### FR-07 Safe commit

Only validated state transitions may be committed.

### FR-08 Auditability

Every accepted state must record:
- previous version
- input turn
- parsed operation
- state diff
- validation result
- timestamp

### FR-09 Clarification

When a request cannot be safely resolved, return a concise question that identifies exactly what is missing or ambiguous.

### FR-10 Evaluation

Run a benchmark over saved dialogues and report all required metrics without hiding per-class performance.

## 9. Non-functional requirements

- Deterministic state engine.
- LLM temperature 0 for evaluation.
- Schema validation for every model output.
- Unit-testable core without LLM calls.
- Retry once on malformed LLM output, then fail safely.
- Clear logging.
- Reproducible data split with fixed seed.
- No API key required for MVP if local Ollama model is available.

## 10. Success criteria

The MVP is successful when it can process at least 5–8 turn mission dialogues, maintain a versioned mission state, correctly execute the supported update operations, flag conflicts without silently committing them, and produce reproducible benchmark results for all baselines.

The project should report:
- intent accuracy / macro-F1
- entity F1
- operation macro-F1
- conflict macro-F1
- reference-resolution accuracy
- state exact-match / joint-state accuracy
- state-transition accuracy
- clarification-needed F1
- valid structured-output rate
- latency per turn

No single composite “overall score” should replace the individual metrics.
