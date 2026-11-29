# Human validation: two separate studies, both uncollected (2026-11-28)

**No human has written or labelled a single turn for either study.** Nothing in this file is a
result. The two studies answer different questions, use different data and must never be pooled,
averaged or described by one phrase such as "human validation".

| | Study 1 — AERIS-Independent-150 | Study 2 — `final_v1` human audit |
|---|---|---|
| Question | Does the **system** behave correctly on language people actually write? | Do the **benchmark's** utterances and labels mean what the generator intended? |
| Data | 150 turns written by 3–5 people outside the project | 960 turns sampled from the existing 7,856 |
| Labels | assigned by people, before any system output is seen | the generator's gold, judged by people |
| Protocol | `docs/INDEPENDENT_DATASET_PROTOCOL.md` | `docs/HUMAN_AUDIT_PROTOCOL.md` |
| Can support | claims about system behaviour on unseen human wording | claims about benchmark quality |
| Cannot support | claims about benchmark quality | **any** claim about system correctness |
| Status | protocol, brief, schema and agreement script exist; `independent/collected/` is empty | sample, workbook and gold key exist; **annotator assignment now exists**; no annotations |

## What was prepared in this phase

Study 2 could not be run: the protocol specifies a deterministic Set A / Set B / Shared partition
and blind repeats, but the exported workbook carried none of it and every `annotator_id` was blank.
That gap is now closed.

```
.venv/bin/python scripts/human_audit_assign.py --out human_audit/assignment
```

Produces, from the frozen dataset and the protocol's seed, refusing to overwrite:

- `assignment.csv` — all 960 turns with cell, relative index, set and repeat ownership;
- `annotator_1.csv`, `annotator_2.csv` — **blind** sheets: an opaque item id, the dialogue history
  before the turn, the utterance, and empty answer columns. No gold, no example id, no dialogue id.

Checked by `tests/unit/test_human_audit_assignment.py` and verified against the protocol:
Set A 360, Set B 360, Shared 240, exactly 5 shared per cell, 96 blind repeats, every repeat owned by
an annotator who already has that turn, byte-identical output on a second run.

`human_audit/gold_key.csv` must never be given to an annotator.

## What each study can actually establish, at its planned size

```
.venv/bin/python analysis/human_study_precision.py --out experiments/audit_phase2/human_study_precision.json
```

**Study 1 is small.** Per-phenomenon accuracy is known only to roughly ±18 pp (25-turn cells) to
±27 pp (9-turn cells). A paired P-LLM/B2 comparison needs at least **6 disagreeing turns, all in the
same direction**, before an exact McNemar p can fall below 0.05. Plan it as qualitative evidence:
whether people phrase revisions in ways the 105 templates never produce, and whether the system
commits anything unsafe on them. Do not plan to rank systems per phenomenon, and do not promise a
significance test in the protocol.

**Study 2 is precise overall and weak per cell.** 960 of 7,856 turns is 12.2 % of the benchmark. An
observed 5 % defect rate lands within about ±1.5 pp, which is enough to say whether the benchmark is
broadly sound. But a 20-turn cell misses a true 5 % cell-level defect rate about **36 %** of the
time (and a 2 % rate about 67 % of the time), so "no defect found in this family" is weak evidence
about that family. The 240 double-annotated items pin raw agreement to about ±5 pp.

If per-family conclusions matter, the cell size has to grow before anyone starts annotating;
afterwards is too late.

## Gates — do not cross these

1. Neither study may be described as complete, partial or promising until real annotations exist and
   the corresponding analysis has run. `scripts/independent_agreement.py` already refuses without
   data; keep that behaviour for every analysis added later.
2. The 20-item post-freeze probe
   (`experiments/audit_phase2/post_freeze_probe_results.json`) is **not** either study. It was
   written by the same person who wrote the code it tests. It is a development signal only.
3. Agreement with `final_v1` gold is not human validation, however many turns it covers.
4. Study 2 findings change the **generator**, never the frozen files (DEC-047): fix the source, bump
   the version, regenerate, revalidate.
5. Freeze the code and the protocol before Study 1 is run, and run it once. It is the only
   uninspected evaluation data the project will have; spending it on a tuning loop wastes it.

## Still needed from people

Contributor recruitment and consent for Study 1; two annotators plus an adjudicator for Study 2;
a decision on cell size; ethics or data-protection clearance if contributors are external; and an
owner for each study. None of this can be automated.
