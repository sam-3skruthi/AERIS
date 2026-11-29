# AERIS-Independent-150: protocol for a human-authored, human-labelled evaluation set

**Status: INFRASTRUCTURE COMPLETE, DATA COLLECTION NOT STARTED.** No contributor has written a turn
and no annotator has labelled one. Every file under `independent/` that would hold human data is
empty or a template. Nothing in this protocol may be reported as a result until real people have
done the work and `scripts/independent_agreement.py` has produced an agreement report.

## 1. Why this set exists
The frozen `final_v1` benchmark is generated: its gold labels are produced by the *same* deterministic
resolver, validator and engine that the evaluated system uses, and its utterances come from 105
templates. Agreement with that gold is therefore internal consistency, not evidence that the system
understands operators. This set breaks both circularities at once:
- utterances are **written by people** who have never seen the templates or the model's few-shot examples;
- labels are **assigned by people**, independently, before any system output is looked at.

## 2. Target size and composition
**150 turns** across **30–40 multi-turn dialogues** (4–6 turns each), from **3–5 contributors** who are
not members of the project team. Dialogues, not isolated utterances: the phenomena under test only
exist across turns.

Target composition (a quota, not a guarantee; the achieved composition is reported as collected):

| Phenomenon | Target turns | What makes a turn count |
|---|---|---|
| Pronoun / coreference | 25 | refers to an earlier object with "it", "that", "that one", "the other one" |
| Ellipsis | 15 | omits the verb or the target, recoverable only from context |
| Follow-up modification | 25 | changes an object introduced in an earlier turn |
| Removal | 12 | cancels an existing task |
| Override | 12 | explicitly supersedes an earlier restriction |
| Ambiguous reference | 15 | a competent operator could not tell which object is meant |
| Pending clarification answer | 12 | answers a question the system would have to ask |
| Conflict | 15 | contradicts an active restriction or an existing task |
| Unsupported request | 10 | outside the mission ontology (ground robots, refuelling, …) |
| Valid no-op | 9 | acknowledgement or a request whose effect already holds |

Totals exceed 150 because a turn may satisfy several categories; the quota is on *coverage*, and the
collected distribution is reported exactly as it comes out.

## 3. Phase A — elicitation (contributors)
1. A contributor receives `independent/CONTRIBUTOR_BRIEF.md` and `independent/scenarios.csv`.
   They receive **no** template list, **no** few-shot examples, **no** sample utterances from
   `final_v1`, and **no** access to the running application. This is the single most important rule:
   showing any of those would reproduce the distribution this set is meant to escape.
2. They write dialogues into `independent/collected/<contributor_id>.csv`
   (`dialogue_id, turn_id, utterance` plus a free-text `situation` note per dialogue).
3. Contributors are told which *situations* to cover (scenario briefs), never which *words* to use.
   This is enforced mechanically: `scripts/verify_elicitation_blinding.py` fails if the
   contributor-facing files contain any dataset utterance, template id, dataset entity name, gold
   label vocabulary, or **any quoted example instruction at all** — including invented ones, which
   still anchor phrasing toward the authors' own distribution. Current result:
   `docs/ELICITATION_BLINDING_CHECK.md` (no leakage).
4. A contributor may not annotate their own dialogues in Phase B.

## 4. Phase B — independent annotation (annotators)
1. `scripts/independent_build_sheet.py` turns the collected dialogues into
   `independent/annotation/<annotator_id>.csv`: the dialogue history before the turn, the utterance,
   and empty label columns — and nothing else. Annotators therefore never see system output, any
   synthetic gold label, or each other's sheets; the builder has no access to a system and writes no
   predicted value. Sheets are shuffled per annotator so fatigue does not align across annotators.
2. **Every turn is labelled by at least two annotators** (full double annotation, not a shared subset,
   because 150 turns is small enough to afford it).
3. Labels per turn (schema in `independent/schema.json`):
   - `operation` ∈ ADD, MODIFY, REMOVE, OVERRIDE, CLARIFY, NO_OP
   - `target` — the object the instruction acts on, written as free text naming it from the dialogue
     (e.g. "the Zone A survey"); `AMBIGUOUS` if it cannot be determined; `NONE` if there is none
   - `parameters` — free text, the changed values only (e.g. "priority=highest", "to Zone B")
   - `expected_validation` ∈ VALID, NEEDS_CLARIFICATION, UNSUPPORTED_REQUEST, INVALID_REQUEST
   - `expected_transition` ∈ COMMITTED, NO_CHANGE, NOT_APPLIED
   - `clarification_needed` ∈ YES, NO
   - `rationale` — free text, optional but requested whenever a label is not obvious
4. Annotators are trained on a **calibration set of 10 turns drawn from `final_v1`** (never from this
   set), discussed openly, then discarded. Calibration items are excluded from all reported numbers.

## 5. Phase C — agreement and adjudication
1. `scripts/independent_agreement.py` computes **pre-adjudication** agreement on the raw sheets:
   per-field raw agreement, Cohen's kappa (2 annotators) or Fleiss' kappa (3+), and target agreement
   after case/whitespace normalisation. This is reported **as measured**, whatever it is.
2. Every disagreement goes to a third person (the adjudicator), who did not produce either label and
   sees both labels plus both rationales, and records the final label and a reason in
   `independent/adjudicated/labels.csv`.
3. **Pre-adjudication agreement and adjudicated results are reported separately and both are
   published.** A low kappa is a finding about label difficulty, not something to hide or re-run.
4. If kappa on `expected_validation` is below 0.4, the guidelines — not the data — are revised, the
   revision is recorded in the protocol, and annotation restarts from scratch with new annotators.

## 6. Phase D — evaluation
`scripts/run_eval_independent.py` runs any configured system over the adjudicated set using the same
per-turn protocol as the synthetic benchmark, and reports operation accuracy, validation-outcome
accuracy, transition-outcome accuracy, clarification precision/recall/F1, target accuracy, and the
unsafe-commit rate (system committed where humans said NOT_APPLIED), each with Wilson 95% intervals.

**Deliberate limitation: there is no state-exact-match metric on this set.** Human annotators label
operations, targets and outcomes; they do not author complete typed `mission-state/v1` objects, and
deriving a gold state by running our own engine on their labels would reintroduce exactly the
circularity this set is built to remove. State-level agreement therefore remains measurable only on
the synthetic benchmark, and that limitation is reported with the results.

## 7. Threats this set does and does not remove
Removes: template-distribution leakage, few-shot overlap, and gold labels produced by the system under test.
Does **not** remove: the ontology itself is still ours (contributors are told the mission vocabulary
exists, so out-of-ontology requests are elicited deliberately rather than naturally); contributors are
not professional UAV operators unless recruited as such, which must be recorded in
`independent/contributors.csv`; and 150 turns gives wide confidence intervals — roughly ±8 percentage
points on a proportion near 0.5, which is stated with every number reported from it.

## 8. What must be true before any claim is made from this set
- [ ] ≥3 contributors, none from the project team, recorded with their background
- [ ] ≥150 turns collected, composition reported as achieved
- [ ] ≥2 independent annotators per turn, no self-annotation
- [ ] calibration done and excluded
- [ ] pre-adjudication agreement computed and published
- [ ] adjudication complete with recorded reasons
- [ ] only then: systems run and results reported
