# Response to mentor comments

Each comment is answered with what was actually done and where to verify it. Where a comment could
not be satisfied, that is stated plainly rather than deflected.

## 1. "LLM results are only 48 dialogues / 283 turns, and predate a resolver fix"
**Fixed.** Both model systems now cover the **complete test split: 252 dialogues / 1,569 turns each**,
at a recorded clean git commit (`2233920`), prompt v2 (leakage-free), model `qwen3:4b` digest
`359d7dd4bcda`, seed 20260922. An independent completeness check confirms 1,569/1,569 turns per run,
no duplicates, no missing turns and no gold-label drift against the frozen split; failed turns are
present and counted (P-LLM: 12 schema failures, 19 retries; B2: 0 failures, 3 retries). Pre-fix runs
are kept and relabelled historical.
*Verify:* `experiments/runs_fullsplit/*/manifest.json`, `docs/EXPERIMENT_PROVENANCE_INVENTORY.md`.

## 2. "The context ablation is not significant; do not claim a context benefit"
**Accepted. The full split changed the answer on the targeted endpoint only.** Six subsets were defined
from frozen dataset labels with pronoun coreference declared primary. This is an internal record, not
an external registration: the definitions were committed together with the 283-turn results, when each
full-split run had saved 92 turns. On the **complete 1,569-turn test split** the primary endpoint
succeeds: +0.090 [0.038, 0.141], Holm-adjusted p = 0.003.

We do **not** claim a general context benefit:
- **Overall state match is not significantly different:** 810 vs 792 of 1,569; paired exact McNemar
  p = 0.165 (84 vs 66 discordant). Reference-resolution accuracy does improve (227/562 vs 142/564),
  which is a different outcome.
- **More unsafe commits with context (post hoc, paired on the same 300 turns).** As run 20 vs 2
  (both 0, discordant 20/2, p = 1.2e-4, risk difference +0.060, paired 95% CI [+0.031, +0.095]).
- **Correction to our earlier explanation.** We previously said that acting on a *misread reference*
  produces the unsafe commits. The case audit does not support that. 9 of the 20 are caused by a
  defect in our own evaluation harness (validator policy ignored); under the recorded policy the
  comparison is 11 vs 2 (p = 0.022, +0.030 [+0.006, +0.058]). In 10 of the remaining 11 the referent
  was resolved correctly and the model split a time window so that "5 minutes" became a UAV name,
  which the resolver accepted while dropping the window; the 11th inverted a prohibition. The
  invented name is necessary for those 10 commits but is not the only reading error: removing it and
  restoring the window recovers the gold conflict in only 2 of 10. This is not a causal estimate of
  what context does in general. The earlier "tenfold" wording is withdrawn.
- **B2's lower rate is not better conflict detection** (exact conflict verdict on 56 vs 61 of 180 as
  run), and three B2 prohibition inversions fall outside the unsafe metric (`docs/NEGATION_ANALYSIS.md`).

The earlier underpowered 283-turn analysis (+0.133, adjusted p = 0.44) is kept. It is nested in the
full split and is not an independent replication.
*Verify:* `docs/PAIRED_SAFETY_ANALYSIS.md`, `docs/UNSAFE_COMMIT_CASE_AUDIT.md`,
`docs/CONTEXT_SUBSET_ANALYSIS.md`, `docs/CONTEXT_SUBSET_ANALYSIS_283.md`.

## 3. "B1 is unrun"
**Run, completed and independently verified: 283 turns from 48 dialogues.** 46/283 exact state match (0.163), all on turns where gold does not change; 0/223 on gold-changing turns; copying the input would score 60/283; 54/283 outputs violate the state contract. P-LLM scores
150/283 and B2 138/283 on the same turns. B1 changed the state on 1 of 48 gold-unapplied turns, which
reflects that it rarely produced a valid change, not safety. The comparison is not controlled (B1 has no
few-shot examples and a different prompt and limits). The earlier "infeasible" verdict was wrong, and
the earlier "one-time grammar compilation" explanation of a slow first call is withdrawn as unverified.
*Verify:* `docs/B1_EVALUATION_REPORT.md`, `experiments/runs_b1/`.

## 4. "The validator ablation may be circular"
**Agreed, and downgraded.** It is now presented only as a harness sanity check, with the reason
stated: a validator can only remove commits, so the ablation-only-correct cell is 0 by construction,
and 41 of 43 discordant turns carry gold labels produced by that same validator. In its place we add a
non-circular coverage analysis: leave-one-out over all 17 rules shows only 4 change any outcome on the
test split through the rule interpreter. A genuinely independent ablation needs human-adjudicated
conflict labels, which is specified in the independent-set protocol and not yet executed.
*Verify:* `scripts/rule_leave_one_out.py`, `docs/VALIDATOR_RULE_COVERAGE.md`.

## 5. "Correct the ReacTOD citation"
**Verified and corrected — your citation was right in every field.** Checked against the ACL
Anthology record (`2026.trustnlp-main.21`): title, all ten authors in order, *Proceedings of the 6th
Workshop on Trustworthy NLP (TrustNLP 2026)*, pp. 342–352, DOI `10.18653/v1/2026.trustnlp-main.21`,
ACL, San Diego, July 2026, ISBN 979-8-89176-418-7. It was previously cited as an arXiv preprint;
`paper/references.bib` now carries the published record. We also found, and corrected, that **PEACE is
a workshop paper** (ICRA 2026 Workshop on Semantics for Reliable Robot Autonomy), not main proceedings.

## 6. "Only abstracts were read"
**Fixed for the four most relevant works; the statement is now accurate rather than removed.** Full
texts of PEACE, Ping et al. (STL), UAVGENT and ReacTOD were read; the remaining five are abstract-level
and are labelled as such in a per-work coverage table. A nine-dimension comparison matrix replaces the
earlier prose. The review is still **not systematic**, and the manuscript says so and claims a
combination rather than a novel mechanism.
*Verify:* `docs/RELATED_WORK_REVIEW.md`.

## 7. "Title overclaims"
**Adopted your conservative title**: *"Transactional Natural-Language Mission Revision for Multi-UAV
Missions: A Typed-State Framework and Evaluation."* "Context-Aware" stays out: although the
pre-declared endpoint succeeds on the full split, overall state agreement is not significantly
different and unsafe commits are higher with context. "Swarms" is dropped because the system does no
swarm-level coordination.

## 8. "Verify the statistics"
**Recomputed independently and confirmed.** Your two quoted values are correct: P-LLM unsafe commits
2/48 = 4.17%, Wilson 95% CI [1.15%, 13.98%]; P-rules 11/300 = 3.67%, CI [2.06%, 6.45%] (the 11/300
figure belongs to the historical pre-fix run; the corresponding post-fix full-split figure is 13/300 =
4.33%, CI [2.55%, 7.25%]). The CI arithmetic is now unit-tested against the hand-computed value.
Paired tests are used only on matched turns; Holm correction is applied across registered subsets;
effect sizes are reported with bootstrap intervals, not p-values alone.
*Verify:* `tests/unit/test_independent_agreement_math.py::test_wilson_interval_brackets_the_point_estimate`.

## 9. "Conflicting student identifier"
**NOT RESOLVED — this needs you.** We did not guess. The manuscript carries no author names,
affiliations, emails or identifiers; the author block reads "withheld pending confirmation". Please
confirm the correct identifier for the co-author concerned, and the full author list, affiliations and emails,
before submission. Likewise, no repository URL is asserted anywhere, because no accessible public
repository exists; add one only after it is live and the commit is reachable.

## 10. "Human validation and an independent test set"
**Infrastructure complete, data collection not started.** A 150-turn human-authored, human-labelled
set is specified end to end: contributor brief (deliberately showing no example utterances), ten
scenario briefs, annotation schema, blind sheet builder, Cohen/Fleiss agreement with an adjudication
queue, and an evaluation script. Every script **refuses to run** without real data rather than
producing placeholder numbers. No contributor has written a turn; no annotator has labelled one; no
number from this set appears anywhere.
*Verify:* `docs/INDEPENDENT_DATASET_PROTOCOL.md`, `independent/`, and the empty `collected/`.

## 11. "OpenDraft"
**Not available in this environment.** No OpenDraft tool, skill, MCP server or configuration exists
here; a tool search returned unrelated services. The literature work was therefore done with web
retrieval against publisher records, and every bibliographic field was checked field-by-field rather
than generated. We make no claim of having used OpenDraft.
