# Agent Task Prompt Pack

Use one prompt per implementation stage. Run them in order.

## Prompt 1 — Architecture and environment audit

Inspect the repository and runtime environment. Read all project specification files first. Report the current repo structure, Python version, available GPU/CPU/RAM, Ollama availability, and any existing package conflicts. Do not implement features yet. Produce a concise implementation plan and identify any environment-specific constraints.

Acceptance: no feature code changed; plan saved to `docs/ENVIRONMENT_AUDIT.md`.

## Prompt 2 — Core domain implementation

Implement the canonical Pydantic models, mission state repository, typed update operations, deterministic state transition engine, conflict rules, diff generation, and unit tests. The core must work fully without an LLM.

Acceptance: all state-engine tests pass and golden examples demonstrate ADD/MODIFY/REMOVE/OVERRIDE/CLARIFY/NO_OP.

## Prompt 3 — LLM parser

Implement a provider-agnostic LLM interface and Ollama adapter. Use Qwen3-4B-Instruct-2507 as the default configurable model. Use Pydantic JSON Schema structured output. The parser must return only the TurnSemantic schema. Add retries for malformed output and safe failure behavior.

Acceptance: parser smoke test passes on 20 labeled examples; invalid outputs never reach the state engine.

## Prompt 4 — Context and reference resolution

Implement context-aware resolution for task IDs, zones, routes, antecedents, and temporal phrases. Use deterministic resolution whenever the candidate is unique. If multiple candidates exist, return clarification instead of guessing. Add comprehensive tests for pronouns, aliases, “previous”, “that zone”, and explicit cancellations.

Acceptance: reference-resolution test suite covers unique, ambiguous, and unresolved references.

## Prompt 5 — Dataset generator

Implement programmatic generation of UAV mission dialogues according to `03_DATASET_SPEC.md`. Generate structured gold states first, then produce language realizations. Add a validation script that replays every gold transition and verifies consistency.

Acceptance: generate 100 dialogues deterministically and validate 100/100.

## Prompt 6 — Transformer baseline

Implement a lightweight transformer baseline for turn-level intent and entity prediction. Keep it modular and clearly separated from the proposed pipeline. Provide train/evaluate commands and save model metadata.

Acceptance: smoke training completes on a tiny subset and full evaluation emits the required metrics schema.

## Prompt 7 — Stateless LLM baseline

Implement a baseline that receives only the current turn and the schema, without the explicit current mission state. It must return a structured interpretation but may not perform context-aware state mutation. Benchmark it using the same test set as the proposed system.

Acceptance: baseline output is directly comparable to the proposed system.

## Prompt 8 — Evaluation harness

Implement the full evaluation runner and all metrics in `04_EVAL_SPEC.md`. Include per-scenario and per-conflict-class breakdowns, OOD tests, long-context tests, and error taxonomy.

Acceptance: a single command creates all evaluation artifacts.

## Prompt 9 — API

Implement FastAPI endpoints from the TRD. Keep API request/response models separate from domain internals. Add API tests.

Acceptance: a user can create a session and submit at least 5 turns through the API.

## Prompt 10 — Demo UI

Implement a minimal Streamlit UI showing:
- conversation
- current mission state
- state version
- update diff
- conflict/ambiguity warnings
- clarification question
- accepted/rejected status

Acceptance: the full example dialogue can be demonstrated without reading logs.

## Prompt 11 — Research hardening

Review the implementation against the PRD/TRD. Remove accidental scope creep. Verify that every claim in README is supported by the actual implementation. Add missing tests, error logging, reproducibility metadata, and benchmark documentation.

Acceptance: all acceptance tests pass and the repo is reproducible from a fresh environment.
