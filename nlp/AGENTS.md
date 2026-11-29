# AGENTS.md — MissionState-NLP (Phase 1 module)

Tool-agnostic instructions for any coding agent working in `nlp/`.
(Claude-specific context: `CLAUDE.md`; global rules: `../CLAUDE.md`.)

## Project objective

Standalone NLP research prototype for context-aware natural-language UAV
mission updating and conflict resolution. Output is a validated, versioned
mission state (`mission-state/v1`) — never a flight command.

## Read before coding (in order)

1. `spec/README_SPEC.md`
2. `spec/00_RESEARCH_AND_DESIGN_DECISIONS.md`
3. `spec/01_PRD.md`
4. `spec/02_TRD.md`
5. `spec/03_DATASET_SPEC.md`
6. `spec/04_EVAL_SPEC.md`
7. `spec/09_ACCEPTANCE_TESTS.md`
8. `spec/12_SPEC_AUDIT.md` — known discrepancies and how they were resolved
9. `docs/DECISIONS.md` — module decision log
10. `docs/STATE_ENGINE.md` — engine semantics (operations, outcomes, guarantees)
11. `docs/VALIDATION.md` — validation architecture and every rule
12. `docs/CONTEXT.md` — grounding conventions, assumptions, known limits
13. `docs/PARSING.md` — interpreter interface, rule grammar, provider adapter
14. `docs/DATASET.md`, `docs/DATASET_PILOT_REPORT.md`, `docs/FINAL_DATASET_PROTOCOL.md` — dataset design, pilot review, frozen protocol

## Hard boundaries

Never add: ROS, MAVLink, PX4/ArduPilot, CV/VLM/VLA, MARL, radio/network
control, edge deployment, real drone commands.

## Architecture rule

**The LLM interprets; deterministic code validates and mutates state.**
No path exists from model output to a committed state that bypasses
`state/` + `validation/`.

## Code rules

- Pydantic v2 for all schemas; JSON Schema exported for the contract.
- Type hints on public functions; `mypy` clean for `src/`.
- Unit tests for every state operation and conflict rule (no model calls).
- No provider-specific logic in `schema/`, `state/`, `validation/`, `context/`.
- No hard-coded special cases for individual example utterances.
- Every bug fix adds a regression test. Never weaken a test to make it pass.
- Add a dependency only when the task that needs it starts (use extras).

## Research rules

- Never claim novelty without evidence.
- Baseline input conditions are defined explicitly and identically evaluated.
- Preserve exact experiment configurations; save raw outputs.
- Never report only an aggregate metric; never invent results.

## Commands

```bash
uv venv && uv pip install -e ".[dev]"   # setup
uv run pytest -q                        # tests
uv run ruff check . && uv run ruff format --check .
uv run mypy src
```

```bash
uv run python scripts/generate_dataset.py --seed 20260920 --dialogues 64 --out data/frozen/pilot_v7   # frozen; do not overwrite
uv run python scripts/validate_dataset.py --data data/frozen/pilot_v7 --report docs/DATASET_PILOT_VALIDATION.md
uv run python scripts/audit_dataset.py --data data/frozen/pilot_v7 --sample 8 --out docs/DATASET_PILOT_AUDIT.md
uv run python scripts/plan_scaling.py --data data/frozen/pilot_v7 --out docs/DATASET_SCALING_PLAN.md
uv run python scripts/human_audit_sheet.py --data data/frozen/pilot_v7 --out data/frozen/pilot_v7/human_audit_sheet.md
uv run python scripts/capacity_report.py --rounds 30 --schedule weighted --samples 300 --out docs/DATASET_CAPACITY.md
uv run python scripts/dry_run_allocation.py --seed 20260922 --dialogues 1260 --schedule weighted --enumerate --out docs/DATASET_ALLOCATION_DRY_RUN.md
```

Evaluation/API/UI commands are added to this file when those components exist. Any changed command or dependency must be documented here.
