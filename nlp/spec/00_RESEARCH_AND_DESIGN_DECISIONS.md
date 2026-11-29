# UAV NLP Project — Research & Design Decisions

## 1. Project

**Title:** Context-Aware Natural Language Mission Updating and Conflict Resolution for Autonomous UAV Swarms

**Scope:** This implementation is a standalone NLP project. It does not implement computer vision, VLA, MARL, flight control, drone-to-drone networking, or edge orchestration. The output is a validated structured mission state that a future swarm-planning layer can consume.

## 2. Research question

Can a context-aware NLP pipeline maintain an explicit UAV mission state across multi-turn natural-language updates, correctly apply the requested changes, resolve or flag contradictions/ambiguities, and preserve mission-state consistency better than stateless and rule-based baselines?

## 3. What current research says

Recent work already demonstrates natural-language interfaces for UAVs and multi-UAV systems, including structured API/query generation, LLM-driven mission planning, natural-language multi-drone coordination, tactical instruction generation, and LLM-based task allocation. Therefore, the project must **not** claim that natural-language UAV control itself is novel.

TACOS (Drones, 2026) explicitly supports continuous natural-language interaction with multi-UAV systems, translates intent into structured plans, and separates language reasoning from execution. The paper also discusses a Coordinator–Supervisor architecture for context and execution management.

LLM-guided distributed MPC work in IEEE Access (2025) already maps natural-language mission objectives into structured multi-UAV plans and reports adaptability to mid-mission updates.

PKEG (Defence Technology, 2026) already uses intent extraction, knowledge retrieval/graphs, and verification to turn complex tactical UAV commands into structured instructions.

Recent UAV task-allocation papers such as A2C-LLM (2026) and the heterogeneous-toolchain approach (2026) show that high-level semantic reasoning for UAV swarm allocation is an active area.

The 2026 VLA review also positions UAV language/vision/action integration as an established research direction rather than an unexplored concept.

In task-oriented NLP, Dialogue State Tracking (DST) research shows the value of explicitly maintaining a state representation across turns. Recent 2025 work also studies schema-driven prompts, graph-based state representations, and zero-shot/open-vocabulary DST.

## 4. Design implication

The project should be narrower and more measurable than “NLP-controlled UAV swarm.” The core contribution to demonstrate is:

> **Explicit mission-state tracking plus typed update operations and deterministic conflict validation over multi-turn UAV mission conversations.**

The defensible research angle is therefore the **evaluation and engineering of mission-state consistency under evolving UAV instructions**, not generic natural-language control.

## 5. Architecture decision

Use a hybrid architecture:

**LLM for semantic interpretation** → **explicit mission state** → **deterministic update engine** → **conflict/ambiguity validator** → **validated state or clarification request**.

Do not let the LLM directly mutate state without validation.

## 6. Model decision

Primary local LLM candidate: **Qwen3-4B-Instruct-2507**. It is a 4B Apache-2.0 model with 256K native context according to its model card, and is supported for local use through common runtimes. The exact runtime should be selected during environment setup; Ollama is the preferred MVP runtime because it supports JSON-schema structured output and Pydantic validation.

A smaller fallback can be Llama 3.2 3B or Phi-4-mini-instruct if the available hardware is insufficient.

For the research comparison, implement:

1. Rule-based baseline.
2. Transformer baseline for turn-level intent classification/entity extraction.
3. Stateless LLM baseline.
4. Proposed stateful hybrid LLM + deterministic state engine.

## 7. Dataset decision

Do not treat CityNav as the project dataset. CityNav is a large aerial vision-language navigation dataset with natural-language descriptions paired with trajectories, but it does not directly provide the required multi-turn mission-update/conflict labels.

Use CityNav only as a source of aerial/spatial language patterns and citation context.

Build a dedicated UAV Mission Dialogue Dataset using **programmatic scenario generation + controlled paraphrasing + human audit**.

Gold labels must originate from the structured scenario/operation generator, not from the same LLM used for evaluation.

## 8. Core state operations

- ADD
- MODIFY
- REMOVE
- OVERRIDE
- CLARIFY
- NO_OP / ACKNOWLEDGE when an utterance does not change the mission

## 9. Core conflict classes

- Direct contradiction
- Priority conflict
- Resource/capability conflict
- Temporal conflict
- Spatial conflict
- Dependency/order conflict
- Ambiguous reference
- Missing required information
- Unsupported or out-of-schema request

## 10. Example

Turn 1: “Survey Zone A and keep the red corridor as the fallback route.”

Turn 2: “Actually, prioritize Zone C.”

Turn 3: “Keep Zone A active, but only as the backup.”

Expected behavior: the system should retain the mission history, interpret “Zone A” from context, change priority, preserve Zone A as backup, and produce a new validated state plus an auditable diff.

## 11. What should NOT be claimed

- “No existing system supports natural-language UAV control.”
- “No previous work supports multi-UAV natural-language interaction.”
- “This is the first LLM-based UAV mission planner.”
- “This solves autonomous swarm control.”

The implementation is a focused NLP/state-management research prototype that can later become the language layer of a larger hybrid UAV architecture.
