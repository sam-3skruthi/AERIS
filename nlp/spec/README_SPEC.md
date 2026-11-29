# MissionState-NLP — Project Brief for the Coding Agent

MissionState-NLP is a standalone research prototype for context-aware natural-language mission updating in autonomous UAV swarm systems.

The system does **not** fly drones. It transforms conversation into a validated structured mission state that a future autonomous planning layer can consume.

Core loop:

```text
language → semantic turn → context → typed update → deterministic validation → state/diff or clarification
```

The research evaluation compares four systems:

```text
Rule baseline
Transformer baseline
Stateless LLM
Proposed stateful hybrid
```

The project succeeds when it can show, with measurable evidence, how explicit context and deterministic state validation affect multi-turn mission-update accuracy and conflict handling.

## Index

| File | Purpose |
|---|---|
| `00_RESEARCH_AND_DESIGN_DECISIONS.md` | Research question, prior work, architecture/model/dataset decisions |
| `01_PRD.md` | Product requirements |
| `02_TRD.md` | Technical requirements (stack, architecture, schemas, API) |
| `03_DATASET_SPEC.md` | Dataset generation and quality requirements |
| `04_EVAL_SPEC.md` | Systems, metrics, ablations, error taxonomy |
| `05_AGENT_MASTER_PROMPT.md` / `06_AGENT_TASK_PROMPTS.md` | Coding-agent operating instructions and task sequence |
| `07_LLM_PROMPTS.md` | Prompt contracts for parser, clarifier, paraphraser, error analysis |
| `08_REPO_STRUCTURE.md` | Original layout — **superseded**, kept for provenance |
| `09_ACCEPTANCE_TESTS.md` | Acceptance scenarios A1–A14 |
| `10_RISK_REGISTER.md` | Risks and mitigations |
| `11_RESEARCH_REFERENCES.md` | Citations (unverified in-session; verify before write-up) |
| `12_SPEC_AUDIT.md` | **Audit of all of the above** — contradictions, gaps, open questions |
| `FUTURE_MODULE_INTERFACES.md` | The `mission-state/v1` contract for later phases |
| `IMPLEMENTATION_PLAN.md` | Sprint plan |
| `schemas/` | Generated JSON Schema for the contract |

Module decisions: `../docs/DECISIONS.md`. Environment: `../docs/ENVIRONMENT_AUDIT.md`.
