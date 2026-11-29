# Paper readiness report (honest assessment, 2026-11-23)

**Verdict: not ready for submission to a competitive venue.** The manuscript is a coherent, compiling
engineering-and-benchmark draft whose every number is traceable, but the evidence is thin.

## What the evidence supports
- An end-to-end, tested pipeline confining a local LLM (Qwen3-4B) to interpretation, with deterministic
  resolution, validation and atomic versioned transitions, persistence and a UI/API.
- On the synthetic benchmark: a real LLM interpreter strongly outperforms the rule grammar on operation
  accuracy (0.908 vs 0.534 on 283 shared turns) and state match (0.484 vs 0.286).
- For the rule interpreter, removing the validator multiplies unsafe commits (11→55 of 300) and lowers state
  match (44 vs 0 discordant turns).

## What it does not support
- A benefit of the context mechanism (P-LLM vs B2: p=0.57).
- Operational accuracy (gold shares code with the system; template language; no human audit).
- Unsafe-commit freedom: P-LLM committed 2/48 and B2 1/48 gold-NOT_APPLIED turns; wrong-commit rate 0.347.
- Novelty (9 abstracts read; no systematic review). Any comparison with published systems.
- Anything about real UAVs or simulation.

## Blockers before submission
1. Human audit with inter-annotator agreement (protocol exists, not executed) and an independent challenge set.
2. Rerun LLM systems on the fixed code, on the full test split, with more models/seeds (and B1).
3. Systematic literature review; choose venue; page-limit formatting; figures.
4. Investigate the large false-rejection and wrong-commit rates (prompt/model, constraint-target omission).
5. Ethics/data/licence statements; author block.
