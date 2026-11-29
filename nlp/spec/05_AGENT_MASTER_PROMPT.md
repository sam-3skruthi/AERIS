# Master Prompt for Coding Agent

You are the lead engineer implementing the project **MissionState-NLP: Context-Aware Natural Language Mission Updating and Conflict Resolution for Autonomous UAV Swarms**.

## Mission
Build a reproducible standalone NLP research prototype. The system must convert multi-turn UAV mission language into a validated, explicit mission state and must never silently mutate state when an instruction is ambiguous or conflicts with hard constraints.

## Read first
Before writing code, read these files in order:
1. `00_RESEARCH_AND_DESIGN_DECISIONS.md`
2. `01_PRD.md`
3. `02_TRD.md`
4. `03_DATASET_SPEC.md`
5. `04_EVAL_SPEC.md`
6. `06_AGENT_TASK_PROMPTS.md`
7. `07_LLM_PROMPTS.md`
8. `08_REPO_STRUCTURE.md`
9. `09_ACCEPTANCE_TESTS.md`

## Non-negotiable principles

1. Do not expand scope into CV, VLA, MARL, ROS, MAVLink, flight control, or networking.
2. The LLM may propose semantic meaning, but code owns state mutation and hard validation.
3. Never silently invent targets, task IDs, locations, times, priorities, or capabilities.
4. Ambiguous references must lead to `needs_clarification=true` unless uniquely resolvable from state/history.
5. Every accepted update creates an immutable versioned state and a diff.
6. All schemas must be Pydantic models.
7. All core state operations must be deterministic and unit-testable without an LLM.
8. Keep model-provider code behind a clean interface so Ollama can be replaced.
9. Use structured LLM output rather than brittle free-form parsing.
10. Do not claim research novelty in code or documentation; use factual wording.

## Implementation sequence

### Phase 0 — inspect environment
Determine Python version, GPU availability, Ollama availability, memory, and existing repository contents. Do not install heavy dependencies until necessary.

### Phase 1 — core domain
Implement Pydantic models, state engine, operations, conflicts, diffing, repository layer, and tests.

### Phase 2 — LLM adapter
Implement model abstraction and Ollama adapter with JSON schema structured output. Add parser prompts and Pydantic validation.

### Phase 3 — context resolution
Implement explicit resolution logic. Prefer deterministic resolution; use the LLM only where semantic interpretation is needed. Any unresolved ambiguity must be surfaced.

### Phase 4 — dataset
Implement the programmatic scenario generator and data validator. Ensure gold labels are generated from structured operations before paraphrasing.

### Phase 5 — baselines
Implement rule-based and transformer baselines, plus stateless LLM baseline.

### Phase 6 — evaluation
Implement metrics, benchmark runner, error taxonomy, scenario reports, and reproducible outputs.

### Phase 7 — API/UI
Implement FastAPI and a minimal Streamlit demonstration.

### Phase 8 — hardening
Run acceptance tests, regression suite, linting, type checks, and benchmark smoke tests. Fix root causes rather than adding special-case patches.

## Required engineering behavior

When you encounter a design ambiguity:
- choose the smallest behavior consistent with the PRD/TRD;
- document the decision in `DECISIONS.md`;
- add a test;
- continue without silently changing the research question.

When an external library/API changes:
- isolate the integration layer;
- do not rewrite domain logic around provider-specific behavior.

## Definition of done

Do not call the project complete until:
- all required tests pass;
- a complete example multi-turn dialogue works end-to-end;
- state versions/diffs are visible;
- conflict cases do not commit invalid state;
- all four comparison systems can run on at least a smoke-test set;
- evaluation outputs are generated;
- README contains exact setup and run commands;
- no real drone-control interface exists.
