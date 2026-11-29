"""Export a BLIND annotation workbook for the existing human-audit sample (read-only over final_v1).

    .venv/bin/python scripts/export_annotation_workbook.py --out human_audit/

Writes (new files only; refuses to overwrite):
  annotation_workbook.csv  one row per sampled turn: dialogue history up to this turn, the utterance, and EMPTY
                           response columns (Q1-Q9 Y/N/NA, independent interpretation, notes, annotator id).
  gold_key.csv             the gold labels for later offline comparison. KEEP AWAY from annotators.
The sample is the deterministic seed-0 sample of docs/HUMAN_AUDIT_PROTOCOL.md (same function as the existing
human_audit_sheet.md). Assignment to annotators (Set A / Set B / Shared, blind repeats, attention checks,
calibration) is defined by the protocol and is NOT implemented here. No annotation is created or simulated.
"""

import argparse
import csv
import sys
from pathlib import Path

from missionstate.dataset import read_dialogues
from missionstate.dataset.human_audit import CHECKLIST, sample_for_audit


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, default=Path("data/processed/final_v1/dialogues.jsonl"))
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    dialogues = read_dialogues(a.data)
    sample = sample_for_audit(dialogues, seed=a.seed)
    by_id = {d.dialogue_id: d for d in dialogues}
    a.out.mkdir(parents=True, exist_ok=True)
    wb, key = a.out / "annotation_workbook.csv", a.out / "gold_key.csv"
    if wb.exists() or key.exists():
        print("refusing to overwrite existing workbook/key", file=sys.stderr)
        return 1
    qcols = [q for q, _ in CHECKLIST]
    with wb.open("w", newline="") as fw, key.open("w", newline="") as fk:
        w = csv.writer(fw)
        k = csv.writer(fk)
        w.writerow(["export_index", "dialogue_id", "turn_id", "dialogue_history_before", "utterance",
                    *qcols, "independent_operation", "independent_target", "notes", "annotator_id"])  # fmt: skip
        k.writerow(["export_index", "dialogue_id", "turn_id", "split", "family", "gold_operation",
                    "gold_validation", "gold_conflicts", "gold_transition", "categories", "hard_sets"])  # fmt: skip
        for i, ex in enumerate(sample.items, 1):
            d = by_id[ex.dialogue_id]
            hist = " | ".join(
                f"[{t.turn_id}] {t.realization.utterance}"
                for t in d.turns
                if t.turn_id < ex.turn_id
            )
            w.writerow(
                [i, ex.dialogue_id, ex.turn_id, hist, ex.realization.utterance]
                + [""] * (len(qcols) + 4)
            )
            g = ex.gold
            k.writerow([i, ex.dialogue_id, ex.turn_id, ex.split.value, d.scenario.scenario_family, g.operation.value,
                        g.resolution.value, ";".join(c.value for c in g.conflict_types), g.transition.value,
                        ";".join(c.value for c in ex.annotations.categories),
                        ";".join(h.value for h in ex.annotations.hard_sets)])  # fmt: skip
    print(f"wrote {wb} ({sample.size} items) and {key}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
