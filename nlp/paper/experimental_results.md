# Experimental results (human-readable; authoritative tables are generated)

Generated files: `docs/EVALUATION_RESULTS.md`, `docs/EVALUATION_ANALYSIS.md`, `paper/generated/table_main.tex`,
`paper/generated/paired.json`. Reproduce: see `docs/REPRODUCING.md`.

## Runs used (final code; all under `experiments/runs/`)
| system id | role | split / subset | run id |
|---|---|---|---|
| llm | P-LLM (proposed): Qwen3-4B + full pipeline | test / 48 dialogues (3 per family), 283 turns | 20261123T164051Z_llm_test |
| llm_nocontext | B2: same LLM, no history/salience/pending | same 283 turns | 20261123T164051Z_llm_nocontext_test |
| rules, rules_nocontext, rules_novalidation | P-rules, B0, ablation A1 | full test (1,569 turns) | 20261123T164050Z / …53Z / …57Z |
| same three | same | LLM-matched subset (283 turns) | 20261123T164052Z / …55Z / …59Z |
Superseded (kept for transparency, not used): `experiments/superseded/` (pre-fix P-LLM run; crashed B2 log).
Raw logs: `experiments/logs/`.

## Verification of P-LLM vs B2 comparability (2026-11-23)
48/48 dialogues each, 283/283 turns each; identical dialogue ids, example order, utterances and gold; identical
dataset hashes; identical model (qwen3:4b, digest 359d7dd4bcda…), inference settings and prompt; identical
validator policy (top_only). Only the context visibility differs. P-LLM: 281/283 interpreted (2 SchemaViolationError
after retry). B2: 283/283. Per-attempt retries are not recorded by the runner; the Ollama server log shows 570
chat requests for 566 turns (≈4 retries in total, not attributable per system). Wall clock 3006 s / 2994 s (two
runs shared one GPU). Runs executed concurrently; temperature 0 with fixed seed, but bitwise reproducibility of
Ollama outputs across hardware is not guaranteed.

## Headline numbers (subset, 283 turns; Wilson 95% CI)
| system | interpreted | op. acc | state exact | unsafe commits | wrong commits | false rejections |
|---|---|---|---|---|---|---|
| P-LLM | 281/283 | 0.908 [0.869,0.937] | 0.484 [0.426,0.542] | 2/48 | 42/121 | 104/223 |
| B2 | 283/283 | 0.905 [0.865,0.934] | 0.470 [0.413,0.528] | 1/48 | 32/106 | 118/223 |
| P-rules | 206/283 | 0.534 [0.475,0.591] | 0.286 [0.237,0.341] | 3/48 | 22/46 | 180/223 |
Paired P-LLM vs B2 (state exact): 16 vs 12 discordant, exact McNemar p=0.57 → no significant difference.
Rules, validator ablation (full split): unsafe 11/300 → 55/300; discordant 44 vs 0, p≈1e-13 (rule interpreter only).

## Not run / not possible here
B1 transformer baseline; ablations A2–A6; multiple seeds/models; human evaluation; independent challenge set.
