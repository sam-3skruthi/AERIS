# Human validation readiness (2026-11-29)

**Both studies are UNCOLLECTED. No person has written or labelled a single turn for either.**
Nothing in this file is a result. Supersedes `docs/HUMAN_VALIDATION_READINESS.md` (Phase 3), which
remains accurate on the design arithmetic.

The two studies answer different questions, use different data, and must never be pooled, averaged,
or described together as "human validation".

| | Study 1 — AERIS-Independent-150 | Study 2 — `final_v1` benchmark audit |
|---|---|---|
| Question | does the **system** behave correctly on language people actually write? | do the **benchmark's** utterances and labels mean what the generator intended? |
| Data | 150 turns written by 3–5 people outside the project | 960 turns sampled from the existing 7,856 |
| Can support | claims about system behaviour on unseen human wording | claims about benchmark quality |
| Cannot support | claims about benchmark quality | **any** claim about system correctness |
| Blocking need | contributors, consent, annotators | annotators, adjudicator |

## A defect found and fixed in this phase: the blind repeats were not blind

Phase 3 generated the Study 2 sheets with item ids `P001…` for first showings and `R001…` for the
96 blind repeats. The protocol requires that "annotators are not informed which items are repeats",
and a different prefix tells them exactly that. An annotator who notices can make the consistency
check meaningless simply by trying to remember.

Fixed. Every item on a sheet now carries one opaque id in a single space (`A1-001` … in shuffled
order), so a repeat is indistinguishable from a first showing. The mapping back to the benchmark,
and which showings are repeats, is written to `annotator_<n>_key_PRIVATE.csv`, which stays with the
researcher. Regenerate with:

```
.venv/bin/python scripts/human_audit_assign.py --out human_audit/assignment
```

## Study 2 sheets: verified against every requirement

| Requirement | Result |
|---|---|
| No gold labels | None. The only label-shaped columns (`Q1`–`Q9`, `independent_operation`, `independent_target`, `notes`) are the annotator's own, and all are blank. |
| No internal example ids | None. Ids match `A[12]-\d{3}`; no `D#####` appears in any history or utterance. |
| No dialogue ids | None. |
| Sufficient prior context | Every turn carries the full dialogue before it. 137 and 119 rows have no history because they are first turns of a dialogue. |
| Blind-repeat protocol preserved | 96 repeats, one id space, every repeat owned by an annotator who already holds that turn, and each repeat's text identical to its first showing. |
| Byte-reproducible from the documented seed | Yes. Two runs produce identical files; the script refuses to overwrite an existing assignment. |
| Partition matches the protocol | Set A 360, Set B 360, Shared 240, exactly 5 shared per 20-turn cell across all 48 cells. |

`human_audit/gold_key.csv` **and** the new `*_key_PRIVATE.csv` files must never be given to an
annotator.

## What is now ready

| Artefact | Path | State |
|---|---|---|
| Contributor brief (deliberately shows no example sentences) | `independent/CONTRIBUTOR_BRIEF.md` | ready |
| Scenario briefs | `independent/scenarios.csv` | ready, 10 situations |
| Annotation and adjudication schema | `independent/schema.json` | ready |
| **Consent and privacy information** | `independent/CONSENT_AND_PRIVACY.md` | **new** — template, needs institutional review |
| **Recruitment notes and role rules** | `independent/RECRUITMENT.md` | **new** — template, needs a named contact |
| Study 2 sampling, workbook, gold key | `human_audit/` | ready (960 turns) |
| Study 2 annotator assignment and blind sheets | `human_audit/assignment/` | ready, blinding defect fixed |
| Study 1 blind sheet builder | `scripts/independent_build_sheet.py` | ready |
| Study 1 agreement analysis | `scripts/independent_agreement.py` | ready, refuses without data |
| Study 1 evaluation | `scripts/run_eval_independent.py` | ready, refuses without data |
| **Study 2 agreement, self-consistency and adjudication queue** | `scripts/human_audit_agreement.py` | **new** |
| Design precision calculations | `analysis/human_study_precision.py` | ready |

### The new Study 2 analysis

`scripts/human_audit_agreement.py` computes raw agreement and Cohen's κ per checklist question over
the 240 shared items, self-consistency over the blind repeats, and writes an adjudication queue of
every disagreement for a third person to settle. It deliberately **never reads `gold_key.csv`**: it
measures what the annotators said, and comparing that with the generator's gold is a separate step
after adjudication. A test enforces that no executable string in the script names the gold key.

Three refusal behaviours are tested: no sheets returned, sheets returned blank, and — the one that
matters most — a question where both annotators used a single label throughout reports κ as `null`,
never as 1.0, because κ is undefined there and reporting perfect agreement would be a lie.

Fixtures in `tests/unit/test_human_audit_agreement.py` exercise the arithmetic. They are fixtures,
not annotations; no number from them is a study result.

## What each study can establish, at its planned size

Unchanged from Phase 3 and worth repeating before anyone spends days on this:

- **Study 1 is small.** Per-phenomenon accuracy is known to about ±18 pp (25-turn cells) to ±27 pp
  (9-turn cells). A paired P-LLM/B2 comparison needs at least **6 disagreeing turns, all one way**,
  before an exact McNemar p can fall below 0.05. Plan it as qualitative evidence; do not promise
  per-phenomenon significance in the protocol.
- **Study 2 is precise overall and weak per cell.** 960 of 7,856 turns is 12.2 %. An observed 5 %
  defect rate lands within roughly ±1.5 pp. But a 20-turn cell misses a true 5 % cell-level defect
  rate about **36 %** of the time, so "no defect found in this family" is weak evidence about that
  family. If per-family conclusions matter, raise the cell size **before** annotation starts.

## Gates — do not cross these

1. Neither study may be called complete, partial or promising until real annotations exist and the
   analysis has run. Every analysis script refuses without data; keep it that way.
2. The 20-item post-freeze probe is not either study. Same author as the code it tests.
3. Agreement with `final_v1` gold is not human validation, however many turns it covers.
4. Study 2 findings change the **generator**, never the frozen files (DEC-047).
5. **Freeze the code and the protocol before Study 1 is run, and run it once.** It is the only
   uninspected evaluation data the project will ever have in this form. The development-split model
   evaluation in this phase exists precisely so that code decisions can be made without spending it.

## Still needed from people

Institutional ethics or data-protection sign-off; a named contact for questions; 3–5 contributors
and their consent; two annotators per study plus an adjudicator; a decision on Study 2's cell size;
and an owner for each study. None of this can be automated.
