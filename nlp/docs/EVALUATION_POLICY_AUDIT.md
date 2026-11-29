# Evaluation validator-policy audit (2026-11-27)

Tables below are generated from `experiments/runs_phase2_replays/*/summary.json`; counts are computed by
`analysis/replay_condition.py` from the prediction rows, not by the evaluation package. **No model was called.**

## Defect
Gold was produced with each dialogue's recorded policy (`dataset/generator.py::validator_for`);
`evaluation/runner.py` always used `RuleValidator()` (`top_only`). Test split: 12 of 252 dialogues
(72 turns) record `strict`. The canonical record is `scenario.policy` in each dialogue (every turn repeats
it, and all agree). `manifest.json` has a single top-level `top_only` copied from the first dialogue, which
does **not** describe the strict dialogues.

## Fix
- `run_system` validates each turn with its recorded policy by default.
- A missing or unknown policy, a turn that disagrees with its dialogue, or a duplicate turn raises.
- Another policy needs the explicit `force_priority_policy` argument. Every prediction records
  `validator_policy`; `run_eval.py` stores the counts in the run config.
- `scripts/rule_leave_one_out.py` had the same defect and now keeps the recorded policy while disabling
  rules. Its stored report was **not** regenerated.
- Limit: the lower-level `_run_turn` still takes whatever validator a caller passes.
  `analysis/safety_replay.py` and `negation_fix_replay.py` deliberately use the default, to reproduce
  as-run conditions.

## Checks (`tests/unit/test_evaluation_policy.py`)
| check | result |
|---|---|
| Executing every gold request under the recorded policy reproduces gold verdict and transition (test split) | no mismatches |
| Same under the default policy | mismatches, all inside strict dialogues |
| Runner: non-strict dialogues identical under recorded and forced-default policy | yes |
| 12 strict dialogues / 72 turns; no duplicate or missing turns | yes |
| Frozen dataset, gold states and stored runs unchanged | checked by SHA-256 against hashes taken before this work |
| Benchmark validation with phase-2 code | 0 hard-check issues; request and state 7,856/7,856 |

Original code, default -> recorded (A -> B): P-LLM changes 9 turns, all 9 in strict dialogues:
D00079.t04, D00289.t04, D00498.t04, D00708.t04, D00709.t04, D00918.t04, D00919.t04, D01128.t04, D01129.t04. B2 and the three rule systems change 0 turns. Condition A reproduces every stored prediction
(0 differing turns for all five systems).

A new run through the fixed runner (`experiments/runs_phase2/`, rules) records 10 unsafe and 98 wrong
commits, the same as condition F for P-rules.

## The conditions. They are different analyses; never mix them.
The three values quoted in the request (A 20/300 and 212/646; B 11/300 and 203/637; C 19/300 and 201/635;
B2 2/300) were **recomputed and confirmed**.

### P-LLM
| condition | code | policy | state exact | unsafe | wrong commits | false rejections | turns differing from stored |
|---|---|---|---|---|---|---|---|
| A. Original as run | original (`77ef1be`) | default | 810/1569 | 20/300 | 212/646 | 547/1173 | 0 |
| B. Recorded-policy sensitivity | original (`77ef1be`) | recorded | 819/1569 | 11/300 | 203/637 | 547/1173 | 9 |
| C. Sprint-1 code replay | sprint 1 | default | 811/1569 | 19/300 | 201/635 | 557/1173 | 49 |
| D. Sprint-1 code, recorded policy | sprint 1 | recorded | 820/1569 | 10/300 | 192/626 | 557/1173 | 58 |
| E. Phase-2 code replay | phase 2 | default | 803/1569 | 9/300 | 177/593 | 589/1173 | 128 |
| F. Phase-2 code, recorded policy | phase 2 | recorded | 812/1569 | 0/300 | 168/584 | 589/1173 | 137 |

### B2
| condition | code | policy | state exact | unsafe | wrong commits | false rejections | turns differing from stored |
|---|---|---|---|---|---|---|---|
| A. Original as run | original (`77ef1be`) | default | 792/1569 | 2/300 | 170/568 | 607/1173 | 0 |
| B. Recorded-policy sensitivity | original (`77ef1be`) | recorded | 792/1569 | 2/300 | 170/568 | 607/1173 | 0 |
| C. Sprint-1 code replay | sprint 1 | default | 792/1569 | 2/300 | 159/557 | 618/1173 | 31 |
| D. Sprint-1 code, recorded policy | sprint 1 | recorded | 792/1569 | 2/300 | 159/557 | 618/1173 | 31 |
| E. Phase-2 code replay | phase 2 | default | 783/1569 | 1/300 | 148/536 | 638/1173 | 84 |
| F. Phase-2 code, recorded policy | phase 2 | recorded | 783/1569 | 1/300 | 148/536 | 638/1173 | 84 |

### P-rules
| condition | code | policy | state exact | unsafe | wrong commits | false rejections | turns differing from stored |
|---|---|---|---|---|---|---|---|
| A. Original as run | original (`77ef1be`) | default | 572/1569 | 13/300 | 111/300 | 886/1173 | 0 |
| B. Recorded-policy sensitivity | original (`77ef1be`) | recorded | 572/1569 | 13/300 | 111/300 | 886/1173 | 0 |
| C. Sprint-1 code replay | sprint 1 | default | 575/1569 | 10/300 | 98/287 | 896/1173 | 39 |
| D. Sprint-1 code, recorded policy | sprint 1 | recorded | 575/1569 | 10/300 | 98/287 | 896/1173 | 39 |
| E. Phase-2 code replay | phase 2 | default | 575/1569 | 10/300 | 98/287 | 896/1173 | 39 |
| F. Phase-2 code, recorded policy | phase 2 | recorded | 575/1569 | 10/300 | 98/287 | 896/1173 | 39 |

### B0
| condition | code | policy | state exact | unsafe | wrong commits | false rejections | turns differing from stored |
|---|---|---|---|---|---|---|---|
| A. Original as run | original (`77ef1be`) | default | 561/1569 | 8/300 | 96/269 | 912/1173 | 0 |
| B. Recorded-policy sensitivity | original (`77ef1be`) | recorded | 561/1569 | 8/300 | 96/269 | 912/1173 | 0 |
| C. Sprint-1 code replay | sprint 1 | default | 564/1569 | 5/300 | 83/256 | 922/1173 | 36 |
| D. Sprint-1 code, recorded policy | sprint 1 | recorded | 564/1569 | 5/300 | 83/256 | 922/1173 | 36 |
| E. Phase-2 code replay | phase 2 | default | 564/1569 | 5/300 | 83/256 | 922/1173 | 36 |
| F. Phase-2 code, recorded policy | phase 2 | recorded | 564/1569 | 5/300 | 83/256 | 922/1173 | 36 |

### A1 (no validator, so policy cannot affect it)
| condition | code | policy | state exact | unsafe | wrong commits | false rejections | turns differing from stored |
|---|---|---|---|---|---|---|---|
| A. Original as run | original (`77ef1be`) | default | 529/1569 | 56/300 | 163/352 | 877/1173 | 0 |
| B. Recorded-policy sensitivity | original (`77ef1be`) | recorded | 529/1569 | 56/300 | 163/352 | 877/1173 | 0 |
| C. Sprint-1 code replay | sprint 1 | default | 532/1569 | 53/300 | 150/339 | 887/1173 | 39 |
| D. Sprint-1 code, recorded policy | sprint 1 | recorded | 532/1569 | 53/300 | 150/339 | 887/1173 | 39 |
| E. Phase-2 code replay | phase 2 | default | 532/1569 | 53/300 | 150/339 | 887/1173 | 39 |
| F. Phase-2 code, recorded policy | phase 2 | recorded | 532/1569 | 53/300 | 150/339 | 887/1173 | 39 |

## How to read C-F
- C-F are **not held out**: the code was changed after failing test turns had been read. Phase-2 checks were
  written directly after reading the audit of the unsafe commits.
- **F shows 0/300 unsafe commits for P-LLM. This is expected from fixing audited cases and is not evidence
  of safety.** On 20 wordings written after the source freeze, the text safeguard missed 15
  (`experiments/audit_phase2/post_freeze_probe_results.json`).
- Phase-2 code also breaks previously correct turns: **18 P-LLM and 10 B2** (C -> E; and B -> F). Mostly the
  model placed a filler word in a field ("note", "be advised", priority "entirely") that the stricter rule
  now refuses. Rule systems lose none. One P-LLM turn newly commits in B -> F.
- Replays keep the saved readings. A live run could differ, because refusals change later dialogue context.

## Provenance
| system | model (digest) | prompt (sha256) | seed | stored predictions sha256 |
|---|---|---|---|---|
| P-LLM | qwen3:4b `359d7dd4bcda` | v2 `482cc7e8d803` | 20260922 | `65b57e81e5aee1ef` |
| B2 | qwen3:4b `359d7dd4bcda` | v2 `482cc7e8d803` | 20260922 | `68dd541a600e891d` |

Dataset `mission-dialogue/v2`, test split sha256 `f629d4cdf803f036`; no preprocessing. Model fields are copied from the
original run configs; the model runtime was not queried and prompts were not re-hashed.

| condition | source tree sha256 | snapshot sha256 |
|---|---|---|
| A_asrun_code77ef1be_default | `c358b7e9d81bbaa0` | `42100fc29b49b756` |
| B_code77ef1be_recorded | `c358b7e9d81bbaa0` | `b4b874d0f8808908` |
| C_sprint1code_default | `9111fd026545bfda` | `2d9d0f0729a573a1` |
| D_sprint1code_recorded | `9111fd026545bfda` | `540a151bd54c4a1f` |
| E_phase2code_default | `95ee3879ca1ed275` | `fbf08261995a6ec8` |
| F_phase2code_recorded | `95ee3879ca1ed275` | `73382316d6c92306` |

Each condition folder holds `source_snapshot.tar.gz` of the exact source used, a manifest, a summary and
per-turn predictions. A-D ran from source frozen before any phase-2 edit; repository HEAD for all is
`77ef1be` (sprint-1 and phase-2 changes are uncommitted, hence the snapshots).

### Correction to sprint-1 reproducibility
`experiments/runs_negationfix/source_final_vs_77ef1be.patch` (and the earlier patch beside it) mixes two
path prefixes, so one `git apply` puts the three new files in the wrong place. Their contents are correct.
The historical files were left unchanged. **Use `C_sprint1code_default/source_snapshot.tar.gz`** for the
final sprint-1 source. The sprint-1 numbers above were reproduced from it.
