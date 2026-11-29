# Data and code availability (draft statement)

> **Status: not yet publicly available.** No repository has been published. Do not state public
> availability, or add a URL, until the repository is pushed, accessible, and its URL checked.

## Statement for use **after** publication (complete the brackets)
The source code, the frozen synthetic benchmark, saved per-turn predictions and analysis scripts are
available at **[repository URL and commit, once published]** under **[licence or access terms, once
confirmed]**. Model weights are not redistributed.

## What the project contains
- **Benchmark:** `nlp/data/processed/final_v1/`: synthetic, generator 0.7, seed 20260922, 1,260
  dialogues, 7,856 turns (756/252/252 dialogues). Labels are produced by the project's own code.
- **Predictions:** `nlp/experiments/runs_fullsplit/` (P-LLM, B2; 1,569 turns each),
  `nlp/experiments/runs_final/` (rule systems; 283-turn model runs), `nlp/experiments/runs_b1/` (B1, 283
  turns). Earlier runs are retained and labelled historical.
- **Code:** `nlp/src/`, `nlp/scripts/`, `nlp/analysis/`, `nlp/tests/`.

## Restrictions and unavailable material
- **No licence has been granted** (`pyproject.toml`: `Proprietary-Research`; no `LICENSE` file). Public
  visibility alone would give others no right to reuse the work.
- Nine files of an unused second interface have **unknown authorship**
  (`nlp/docs/UI_FILE_INVENTORY.md`); redistribution rights are unconfirmed.
- The model `qwen3:4b` is obtained separately through Ollama under its own terms.
- If a sanitized publication history is used, its commit hashes differ from those recorded in run
  configurations; see the mapping file in that copy.
- **No completed human annotation, inter-annotator agreement or independent human-authored challenge
  data exist.** Only the protocol and empty collection materials are included.
