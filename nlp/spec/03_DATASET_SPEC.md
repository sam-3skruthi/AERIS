# UAV Mission Dialogue Dataset Specification

## 1. Goal

Train/evaluate systems on multi-turn UAV mission understanding, update application, and conflict detection.

## 2. Unit of data

A **dialogue** is a sequence of 2–8 user turns with:
- an initial mission state
- natural-language turn text
- gold semantic operation per turn
- gold state after each accepted turn
- gold conflict/clarification label

## 3. Schema

```json
{
  "dialogue_id": "D00001",
  "scenario_type": "survey_reprioritization",
  "turns": [
    {
      "turn_id": 1,
      "text": "Survey Zone A and keep Route Red as backup.",
      "gold": {
        "operation": "ADD",
        "intent": "create_mission",
        "conflicts": [],
        "needs_clarification": false,
        "state_after": {}
      }
    }
  ]
}
```

## 4. Scenario families

At minimum:

1. Initial mission creation.
2. Reprioritization.
3. Task addition.
4. Task removal.
5. Task modification.
6. Explicit override.
7. Fallback creation.
8. Spatial reference/coreference.
9. Temporal update.
10. Dependency update.
11. Direct contradiction.
12. Priority conflict.
13. Ambiguous reference.
14. Missing information.
15. Resource/capability conflict.
16. Multi-turn compound update.
17. No-op/acknowledgement.
18. Negation and cancellation.
19. Elliptical language.
20. Long-context accumulation.

## 5. Language variation

Generate controlled variants:
- formal
- conversational
- concise
- indirect
- reordered clauses
- pronouns/anaphora
- synonyms
- imperative vs declarative
- minor grammatical noise

Do not change the underlying gold meaning during paraphrase.

## 6. Generation strategy

### Step A — programmatic ground truth
Generate a mission state and a sequence of typed operations in Python.

### Step B — deterministic labels
Compute gold state transitions and conflict labels with the same rule engine used to verify the dataset.

### Step C — language realization
Produce several natural-language realizations per operation using a language model or curated templates.

### Step D — audit
Human-review a sample from every scenario class.

### Step E — split by scenario
Split complete dialogues, not individual turns, to prevent conversation leakage.

## 7. Suggested scale

MVP:
- 2,000 dialogues total.
- 8,000–12,000 turns.
- 20 scenario families.

Research version:
- 8,000–15,000 dialogues.
- 40,000+ turns.

Test sets:
- standard test
- hard conflict test
- OOD linguistic test
- long-context test

## 8. OOD test design

Hold out:
- unseen target names
- unseen phrasing patterns
- unseen operation combinations
- unseen conflict combinations
- longer turn sequences

## 9. Quality controls

- No duplicate normalized dialogues across splits.
- Every gold transition must be machine-validated.
- Every dialogue must have at least one state-changing turn.
- Hard-test items must be manually audited.
- Keep generation seed and configuration in metadata.

## 10. License and provenance

Keep the project-generated dataset clearly labeled as synthetic/curated research data. Record all templates, prompts, generators, model names, versions, and generation dates.
