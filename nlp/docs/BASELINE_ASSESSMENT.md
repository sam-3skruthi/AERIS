# Baseline assessment (2026-11-27)

**The request text was cut off** inside the list of candidate baselines (after "Context-free LLM
interpreter"). This covers only what was visible. No new model call was made.
Reproduce: `.venv/bin/python analysis/baseline_floor.py --out /tmp/floor.json`
(stored: `experiments/audit_phase2/baseline_floor.json`). As-run predictions only.

## Full test split (state exact match)
| system | all | gold state unchanged | gold state changes |
|---|---|---|---|
| copy-input floor | 396/1569 | 396/396 | 0/1173 |
| P-LLM | 810/1569 | 376/396 | 434/1173 |
| B2 (context-free LLM) | 792/1569 | 394/396 | 398/1173 |
| P-rules | 572/1569 | 383/396 | 189/1173 |
| B0 (rules, no context) | 561/1569 | 388/396 | 173/1173 |

## 283-turn subset
| system | all | unchanged | changes |
|---|---|---|---|
| copy-input floor | 60/283 | 60/60 | 0/223 |
| P-LLM | 150/283 | 58/60 | 92/223 |
| B2 | 138/283 | 59/60 | 79/223 |
| P-rules | 84/283 | 57/60 | 27/223 |
| B0 | 85/283 | 58/60 | 27/223 |
| B1 whole state | 46/283 | 46/60 | 0/223 |

## Reading
- All four interpreter systems exceed the copy-input floor; **B1 does not**. B1's configuration also differs
  (no examples, full prior state, other prompt and limits), so this does **not** show that whole-state
  prediction is inferior. It shows that this B1 is not an informative comparator.
- The copy-input floor makes **0 unsafe commits** and rejects 1,173 of 1,173 legitimate changes. Unsafe
  commits must always be reported with false rejections.
- Post hoc: P-LLM's small overall lead over B2 combines a gain on changing turns (434 vs 398) with a loss
  on unchanged turns (376 vs 394). This split was not pre-declared; no test was run on it.

## Candidates for a stronger comparison (proposals; none run)
| candidate | what it would isolate | needs |
|---|---|---|
| Whole-state prediction with the same few-shot budget, context and limits as P-LLM | a fair test of whole-state output | new model runs; prompt developed on **dev** only |
| Patch/operation-list output applied without the rule validator | contribution of validation with a model interpreter | new code and runs |
| A second model for P-LLM and B2 | whether findings are specific to Qwen3-4B | new runs |

Any new comparison should fix the prompt and code on dev first, then run test once. Since the test split has
now been inspected repeatedly, a **fresh human-authored set** would be far stronger evidence than any new
baseline on the old one.
