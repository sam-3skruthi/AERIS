# Manuscript change report, phase 2 (2026-11-27)

Base: `paper/revised_2026-11-27/main.tex` (**not modified**, nor is the original `paper/overleaf/`).
Line diff: `diff ../revised_2026-11-27/main.tex main.tex`. Compiles with `tectonic main.tex`: 8 pages.
The layout was **not** checked visually (no PDF renderer on this machine). No citation added or removed.

| Section | Change | Evidence |
|---|---|---|
| Abstract | corrections described with their costs and incompleteness | below |
| Benchmark | 113 test turns repeat a training utterance verbatim | `experiments/audit_phase2/benchmark_provenance.json` (field `test_turns_repeating_a_train_utterance_verbatim`) |
| Evaluation defect | runner fixed; independent recount confirms as-run and recorded-policy values | `docs/EVALUATION_POLICY_AUDIT.md` |
| Interpreter comparison | copy-input floor on the full split | `experiments/audit_phase2/baseline_floor.json` |
| Post-hoc correction | second round: counts, lost correct turns, why the zero is not safety, post-freeze probe | `experiments/runs_phase2_replays/`, `experiments/audit_phase2/` |
| Limitations, data availability | consistent with the above | - |

No as-run result, as-run table or figure changed. The existing post-hoc table still reports sprint-1 code only.
Prose numbers for the second round are conditions E and F of the policy audit.

**Not in this paper, and not checked:** any smartphone IMU, DaRUS or window-length content. The request
described such material as part of the current manuscript; it is not in this file or repository.

## Needs a person
Everything in `../revised_2026-11-27/CHANGE_REPORT.md` ("Needs a person") still applies. In addition:
1. Decide whether to include the second correction round at all. Dropping it is defensible; keeping the F
   result without its caveats is not.
2. Confirm the disclosure wording on verbatim train/test repetition.
3. Page limit: still 8 pages.
