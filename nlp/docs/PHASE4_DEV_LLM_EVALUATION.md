# Development-split evaluation with the language model (2026-11-29)

**This is development data.** It is the project's own synthetic benchmark, with gold labels produced
by the project's own resolver, validator and engine. It is **not** a held-out result, **not**
independent human validation, and nothing here belongs in the paper's primary results.

Its purpose is narrow and important: three handovers recorded that the cost of the Phase-2 strict
qualifier rule on real model output was **unknown**, because that rule fires on filler words a
language model puts in fields and the rule interpreter never produces them. Author decision 5 could
not be settled on evidence. It can now.

## Why this was possible, when three handovers said it was not

`docs/ENVIRONMENT_AUDIT.md` describes the development machine as 8 GB, Intel, no Ollama. That is
stale. The machine used here is an Apple M5 with 24 GB running Ollama, and it holds `qwen3:4b` at
**the exact digest recorded by the historical full-split runs**.

| | Historical test runs | This run |
|---|---|---|
| Model | `qwen3:4b` | `qwen3:4b` |
| Digest | `359d7dd4bcdab3d8…` | `359d7dd4bcdab3d8…` — identical |
| Quantisation | Q4_K_M GGUF | Q4_K_M GGUF |
| Prompt | v2, sha256 `482cc7e8d803dc08…` | v2, sha256 `482cc7e8d803dc08…` — identical |
| Temperature / seed | 0.0 / 20260922 | 0.0 / 20260922 — identical |
| Output | schema-constrained to `TurnSemantic`, one retry | same |

Checked by comparing the new run manifests against
`experiments/runs_fullsplit/20261125T154024Z_llm_test/config.json`.

## What was run

Live model, 2,×282 turns, no fabrication anywhere.

| | |
|---|---|
| Split | development only. The script **refuses** to run on the test split. |
| Sample | 3 dialogues per scenario family: **48 dialogues, 282 turns, all 16 families** |
| Systems | P-LLM (with dialogue context) and B2 (context-free) |
| Code at run time | the original `77ef1be` source tree, so the readings are not influenced by any later correction |
| Validator | each dialogue's **recorded** policy |
| Wall clock | 20.8 min (P-LLM) and 151.5 min (B2; it shared the machine for part of its run) |
| Artefacts | `experiments/runs_phase4_dev_llm/` — raw model output per turn, manifest, source snapshot |

Why a 48-dialogue sample rather than all 252: a full development run needs about 75 minutes per
system alone, and the two systems contend badly for the model server. An earlier full-split attempt
was stopped and is kept, clearly marked, in `experiments/runs_phase4_dev_llm_ABORTED/`: its prefix
covers only 10 of 16 families and **must not be analysed**. The stratified sample mirrors the
283-turn protocol already used elsewhere in this project.

The saved readings were then replayed through each later source tree
(`analysis/dev_llm_replay.py`, no model calls, `experiments/runs_phase4_dev_replays/`). Replaying
the original code reproduces the live run exactly for both systems (0 differing turns), which is the
fidelity check that makes the other replays trustworthy.

## Results

P-LLM, 282 development turns:

| Code | State exact | Unsafe /48 | Wrong commits | False rejections /222 |
|---|---|---|---|---|
| original (live) | 162 | 3 | 34/139 | 86 |
| Sprint 1 | 161 | 3 | 34/138 | 87 |
| **Phase 2** | **163** | **0** | **27/130** | **92** |
| Phase 4 | 163 | 0 | 27/130 | 92 |

B2, the same 282 turns:

| Code | State exact | Unsafe /48 | Wrong commits | False rejections /222 |
|---|---|---|---|---|
| original (live) | 157 | 0 | 25/122 | 100 |
| Sprint 1 | 157 | 0 | 25/122 | 100 |
| **Phase 2** | **156** | **0** | **21/117** | **105** |
| Phase 4 | 156 | 0 | 21/117 | 105 |

Turn-level, original → Phase 2:

| | correct → wrong | wrong → correct | unsafe removed | unsafe introduced |
|---|---|---|---|---|
| P-LLM | 2 | 3 | **3 of 3** | 0 |
| B2 | 1 | 0 | 0 (it had none) | 0 |

The three unsafe commits the strict rule removed are exactly the failure the case audit described:
"Keep that one at 10:00 for 5 minutes", "Do this one at 10:00 for 5 minutes", "Do that one at 10:00
for 5 minutes" — the model splits the time window and emits "5 minutes" as a UAV name. The rule
refuses the reading instead of inventing a UAV.

Phase 3 and Phase 4 change nothing on this sample beyond Phase 2.

## The finding that matters most

On the **test** split the same rule cost 18 previously correct P-LLM turns and 10 for B2. On the
**development** split it costs 2 and 1. That is not luck, and it is not evidence that the rule is
cheap:

> Of the 18 P-LLM turns the rule broke on the test split, **16 (89 %) use a template that appears
> only in the test split**. For B2 it is 9 of 10 (90 %). Across the test split as a whole, only 46 %
> of turns use a test-only template.

The development split contains 51 templates, all of which also occur in training; the test split
contains 103, of which 54 are held out. So the model meets far less unfamiliar phrasing on the
development split, produces far less filler, and the rule bites far less often.

**The development split systematically understates the cost of this rule.** Any statement that the
strict qualifier rule is nearly free must be qualified by that, and the number to quote for an
unfamiliar-wording setting is the test-split cost, not this one.

## Recommendation on the strict qualifier rule (author decision 5)

**Retain it**, with the limitation written down. The evidence:

- It removes **every** unsafe commit on this sample (3 of 3 for P-LLM) and introduces none.
- It reduces wrong commits for both systems (34→27 and 25→21).
- Net exact-state agreement is unchanged to within one turn on development data (+1 and −1).
- Its cost is **refusals, not wrong answers**: false rejections rise by 6 and 5 turns here, by far
  more on unfamiliar phrasing. A refusal is visible to the operator and recoverable; a wrong commit
  is neither.

What would change this recommendation: if an operator-facing study showed that the refusal rate on
genuinely novel human wording made the system unusable. That is precisely what Study 1
(AERIS-Independent-150) is for, and it has not been run. **Do not treat this recommendation as
settled until it has.**

Do not generalise beyond this: one model, one prompt, one seed, one quantisation, 282 synthetic
turns whose gold comes from the system's own components.

## Honest limits of the method

1. **Development data, not held out.** The corrections were designed from test-split failures. The
   development split was never inspected turn by turn, which makes it better evidence than the test
   split — not good evidence.
2. **Synthetic gold.** Agreement is with the project's own pipeline.
3. **The readings are fixed.** For P-LLM the interpreter sees a pending question, so a live run under
   the corrected code could read some later turns differently. For B2 the interpreter gets no context
   at all, so its replay is exact. A live Phase-4 P-LLM run was started and abandoned for time; it
   remains the one unmeasured step and is the obvious next experiment.
4. **48 dialogues, not 252.** Stratified by family, but small: 3 unsafe commits is a count, not a
   rate anyone should extrapolate.
5. **Latency here is not comparable** with the historical runs: different machine, and the two
   systems contended for the model server.

## Reproduce

```bash
ollama serve                       # qwen3:4b, digest 359d7dd4bcda…
PYTHONPATH=<original-tree>/src .venv/bin/python analysis/dev_llm_run.py \
    --system llm --label A_original_PLLM --out experiments/runs_phase4_dev_llm --per-family 3
PYTHONPATH=<tree>/src .venv/bin/python analysis/dev_llm_replay.py \
    --source experiments/runs_phase4_dev_llm --label <name> --out experiments/runs_phase4_dev_replays
```

Each source tree is in the `source_snapshot.tar.gz` of its own condition directory. Every run
directory refuses to overwrite an existing one.

**The full 252-dialogue development run is the natural next step** — about 75 minutes per system if
run one at a time — and would remove limit 4. Limit 3 needs a live run of P-LLM under the corrected
code.
