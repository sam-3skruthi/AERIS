# Known limitations (software, research, manuscript)

Ordered by how much they constrain what may be claimed. Nothing here is speculative: each entry
names the evidence or the absence of it.

## A. Claims that CANNOT be made from this work
| Claim | Why not |
|---|---|
| Flight safety / operational UAV safety | No flight, no simulator, no autopilot. Missions are symbolic names; validation is mission-semantic consistency only. |
| Distributed swarm coordination | The system tracks tasks and operator-stated UAV assignments. There is no allocation, formation, inter-vehicle communication or coordination logic. "Multi-UAV" is accurate; "swarm" is not. |
| Context-awareness as a general benefit | On the full split the pre-declared primary endpoint (pronoun coreference) succeeds (+0.090, Holm p=0.003), but overall state match is not significantly different (810 vs 792 of 1,569, p=0.165) and unsafe commits are higher with context (20 vs 2 of 300 as run; 11 vs 2 under the recorded validator policy; post hoc). The nested 283-turn analysis was underpowered (Holm p=0.44). |
| Deterministic validation improves safety | The only ablation available is circular (§C1). It is reported as a harness sanity check. |
| Human-validated accuracy | No human has labelled a single turn. Infrastructure exists; data does not. |
| A released public benchmark | Nothing is published; the project licence is "Proprietary-Research". |
| Superiority over published systems | No published system was re-implemented or run. Comparisons are qualitative, from a non-systematic review. |

## B. Software limitations
1. **Qwen3-4B is experimental.** It passes 14/21 application acceptance checks; rule mode passes 21/21. It frequently omits a constraint's target or a place declaration, after which the system asks instead of acting (safe, but not usable). Rule mode is the dependable path.
2. **Microphone path unverified.** Whisper transcription is verified on a synthesized WAV end-to-end through the API with `input_source=voice`. The browser `st.audio_input` widget, real speech, permissions, accents and noise are untested; a manual acceptance script is in `docs/AERIS_FRONTEND_ACCEPTANCE.md`.
3. **Single process, single file.** Sessions live in one SQLite file; there is no multi-process locking, no auth, no rate limiting. Do not expose the API to a network.
4. **Strict vs lenient reference policy.** The application asks when the previous salient turn did not touch a candidate; the benchmark gold uses the laxer policy. The two are a flag apart, but it means application behaviour and benchmark numbers are not the same configuration.
5. **Nine unreviewed UI files** (`ui/components.py`, `ui/backend.py`, `ui/theme.py`, `ui/evaldata.py`, `ui/views/*`) of unknown authorship remain in the tree, excluded from lint/type gates, unused by any entry point. Preserved deliberately; the owner must decide.
6. **`src/missionstate/parsing/rules.py` fails `ruff format --check`.** Verified to have been unformatted at the baseline commit too; left alone rather than churning a file central to the frozen evaluation.
7. **No clean-environment install was completed.** Two `uv sync --locked` attempts into fresh environments failed on DNS/network errors mid-download, not on the lockfile. `uv lock --check` passes. A clean install remains unverified.

## C. Research limitations
1. **Circular gold.** Gold requests, verdicts, conflicts, transitions and states are produced by executing the project's own resolver, validator and engine. A mistake shared by gold and system is invisible. This is the single most important limitation and it affects every number except the (uncollected) independent set.
2. **The validator ablation is close to tautological.** A validator can only remove commits, so "ablation-only correct" is 0 by construction; 41 of the 43 discordant turns carry gold labels produced by that very validator. Reported as a sanity check only.
3. **Benchmark exercises a small part of the rule set.** Leave-one-out shows only 4 of 17 rules change any outcome through the rule interpreter on the test split (avoid-zone 37 turns, duplicate-task 9, no-fly-window 4, dependency-on-inactive-task 2). The other 13 are covered only by unit tests and possibly by the LLM path, which was not ablated.
4. **Template language.** 105 templates realise all utterances and no person has validated their naturalness. The rule grammar parses 1,115 of 1,569 test turns, and every turn of only 56 of the 103 templates in the test split, so it is a weak baseline. (An earlier '~35% by construction' figure was not verified and is withdrawn.)
5. **LLM scope.** Both model systems cover the whole test split (1,569 turns each): one 4B model, one seed, one prompt.
6. **Seeds.** Temperature-0 decoding makes additional seeds nearly uninformative; seed variance is therefore unmeasured, not shown to be small.
7. **B1 whole-state baseline: complete and verified, and weak.** 46/283 exact state match (0.163), all on turns where gold does not change; 0/223 on gold-changing turns; copying the input would score 60/283; 54/283 outputs violate the state contract. It differs from P-LLM in prompt, examples, context and output limits, so it is not a controlled comparison and does not show that whole-state prediction cannot work. Reproduction was spot-checked on one machine (14/14 identical raw outputs). The cause of one very slow first schema call in the earlier probe (1,052 s) was **not isolated**; calling it grammar compilation is withdrawn. See `docs/B1_EVALUATION_REPORT.md`.
8. **Teacher-forced protocol.** State is resynchronised to gold after every turn, so results are optimistic relative to free-running use. The independent-set script is free-running; the synthetic one is not. They are not comparable turn-for-turn.
9. **Prompt v1 leakage (historical runs).** Two few-shot utterances occur verbatim in the splits (test: 1 turn each). Prompt v2, used by all `runs_final`/`runs_fullsplit` runs, has zero exact overlap. Historical `runs/` results retain the leak and are labelled historical.
10. **Diagnosed-but-unfixed defects.** Error analysis identifies two concrete causes of the dominant failure (51 VALID turns answered UNSUPPORTED): entity-declaration verbs ("register"/"define") have no canonical mapping, and the model sometimes encodes a movement destination as a relation. Neither was fixed, because the diagnosis came from the test split and fixing there would be tuning on test. The clean path is dev-split confirmation, fix, re-run.

11. **Evaluation-harness defect (found 2026-11-26, not fixed).** Gold uses each dialogue's recorded validator policy; `evaluation/runner.py` always uses the default `RuleValidator()`. 12 of 252 test dialogues (72 turns) record `strict`. It changes 9 P-LLM turns (all 9 were counted as unsafe commits) and none for B2 or the rule systems. As-run results remain the record; corrected values are post hoc (`docs/PAIRED_SAFETY_ANALYSIS.md`). Found only through a case audit, so other harness errors cannot be ruled out.
12. **Permissive deterministic layer (diagnosed on test, not fixed).** The resolver accepts any string as a UAV name and returns before reading `temporal` when a resource is present; the vocabulary maps "do not enter" to the positive action `traverse`. All 13 non-harness unsafe commits (11 P-LLM, 2 B2) depend on a permissive resolver or vocabulary step. In the 10 time-window cases the invented name is necessary for the commit, but removing it alone recovers the gold conflict in only 2 (see `docs/UNSAFE_ROOT_CAUSE_CHECK.md`). **Negation:** four saved full-split commits turned a prohibition into a task (1 P-LLM, 3 B2; the B2 ones are wrong but not 'unsafe' commits); `don't cancel` maps to removal (latent). Strict-xfail tests keep it visible; no fix has been made (`docs/NEGATION_ANALYSIS.md`). Future work: develop on the dev split, evaluate on new independent data.
13. **Context safety trade-off is not a causal estimate.** The comparison is post hoc, template-clustered (6-9 templates), labelled by one reviewer, and the ablation removes history from interpreter and resolver together.
14. **Pre-declaration record is weak.** Subset definitions were committed together with the 283-turn results, when each full-split run had saved 92 turns; no external registration exists.

## D. Manuscript limitations
1. Author names, affiliations and student identifiers are withheld pending confirmation; the conflicting-identifier discrepancy is unresolved (see `docs/RESPONSE_TO_MENTOR.md`).
2. No repository URL or commit hash is asserted in the paper, because no accessible public repository exists.
3. No figures: the paper carries tables only. An architecture figure and per-category plots are outstanding.
4. Venue not selected; page limit and template requirements unchecked against a specific call.
5. Literature review covers 9 works, 4 in full text, from 3 targeted searches plus citation following. Not systematic; no recorded query protocol over IEEE Xplore / ACM DL / Scopus.
6. The circulated paper PDF was not in the repository, so the revision could not be diffed against it (`docs/reference/README.md`).
