> **Superseded 2026-09-20** — this file describes the original standalone-repo layout. The adopted layout is in `../README.md` and `../CLAUDE.md` §2; see `12_SPEC_AUDIT.md` A2 and `../docs/DECISIONS.md` DEC-002. Kept for provenance.

# Repository Structure

```text
missionstate-nlp/
├── README.md
├── AGENTS.md
├── pyproject.toml
├── .env.example
├── .gitignore
├── configs/
│   ├── default.yaml
│   ├── models.yaml
│   └── evaluation.yaml
├── docs/
│   ├── PRD.md
│   ├── TRD.md
│   ├── RESEARCH_DECISIONS.md
│   ├── DATASET_SPEC.md
│   ├── EVAL_SPEC.md
│   ├── ENVIRONMENT_AUDIT.md
│   └── DECISIONS.md
├── src/
│   └── missionstate/
│       ├── __init__.py
│       ├── domain/
│       │   ├── models.py
│       │   ├── enums.py
│       │   ├── operations.py
│       │   ├── state_engine.py
│       │   ├── conflicts.py
│       │   └── diff.py
│       ├── context/
│       │   ├── resolver.py
│       │   ├── coreference.py
│       │   └── temporal.py
│       ├── llm/
│       │   ├── base.py
│       │   ├── ollama.py
│       │   └── prompts.py
│       ├── baselines/
│       │   ├── rules.py
│       │   ├── transformer.py
│       │   └── stateless_llm.py
│       ├── data/
│       │   ├── generator.py
│       │   ├── validators.py
│       │   └── schemas.py
│       ├── evaluation/
│       │   ├── metrics.py
│       │   ├── runner.py
│       │   ├── errors.py
│       │   └── reports.py
│       ├── api/
│       │   ├── app.py
│       │   ├── routes.py
│       │   └── schemas.py
│       └── persistence/
│           ├── db.py
│           └── repositories.py
├── app/
│   └── streamlit_app.py
├── data/
│   ├── raw/
│   ├── generated/
│   ├── processed/
│   └── gold/
├── notebooks/
│   ├── 01_data_audit.ipynb
│   ├── 02_baseline_training.ipynb
│   └── 03_error_analysis.ipynb
├── scripts/
│   ├── generate_dataset.py
│   ├── validate_dataset.py
│   ├── train_transformer.py
│   └── run_evaluation.py
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── api/
│   └── regression/
└── outputs/
    ├── metrics/
    ├── reports/
    └── figures/
```

## AGENTS.md requirements

The root `AGENTS.md` should contain:
- project scope
- coding conventions
- test commands
- architectural boundaries
- “never mutate mission state directly from LLM output” rule
- required documentation update rule
- exact run commands
