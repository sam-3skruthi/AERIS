# Evaluation Specification

## 1. Evaluation objective

Measure whether the proposed stateful hybrid system preserves mission meaning across multi-turn updates and handles ambiguity/conflict safely.

## 2. Systems to compare

### B0 — Rule baseline
Keyword/pattern rules with deterministic extraction.

### B1 — Transformer baseline
A small encoder model fine-tuned for turn-level intent classification and token-level entity extraction.

### B2 — Stateless LLM
LLM receives only current user turn plus schema. It does not receive the previous mission state or conversation history as structured context.

### P — Proposed hybrid
LLM semantic parsing + explicit context/state + deterministic update engine + deterministic conflict validator.

## 3. Primary metrics

### Intent accuracy / macro-F1
Correct intent for each turn.

### Entity F1
Micro and macro F1 over entity spans/types.

### Operation macro-F1
ADD/MODIFY/REMOVE/OVERRIDE/CLARIFY/NO_OP.

### Conflict macro-F1
Per conflict category plus aggregate macro-F1.

### Reference resolution accuracy
Percentage of reference-bearing turns whose antecedent/target is resolved correctly.

### Turn state accuracy
Percentage of turns whose resulting mission state exactly matches the gold state.

### Field-level state F1
Compare individual state fields when exact state match fails.

### State-transition accuracy
Percentage of turns where the predicted operation and state transition are both correct.

### Clarification-needed F1
Correctly identifying when the system should ask instead of committing.

### Structured-output validity
Percentage of parser responses accepted by schema validation on first attempt.

### Latency
P50/P95 end-to-end latency per turn.

## 4. Ablations

A1: remove explicit mission state.

A2: remove deterministic conflict engine.

A3: provide conversation history but not explicit state.

A4: use explicit state but remove recent history.

A5: remove reference resolution module.

A6: change LLM model.

These ablations should isolate why state representation and deterministic validation matter.

## 5. Error taxonomy

Every failure should be assigned at least one label:
- missed update
- wrong operation
- wrong entity
- wrong reference
- incorrect overwrite
- accidental deletion
- hallucinated value
- missed conflict
- false conflict
- unnecessary clarification
- failed clarification
- schema error
- state propagation error

## 6. Statistical protocol

Use fixed test data and fixed random seeds for classical models.

For reported neural/LLM results, report mean and standard deviation over at least 3 evaluation runs where the runtime/model introduces nondeterminism. Also report the exact model/runtime configuration.

## 7. Evaluation outputs

Produce:
- `metrics.json`
- `metrics.csv`
- `confusion_matrix.png`
- `error_analysis.csv`
- `per_scenario_results.csv`
- `qualitative_examples.json`

## 8. Research reporting rule

Never hide weak conflict categories behind an average. Always show performance per conflict type and on OOD/long-context tests.
