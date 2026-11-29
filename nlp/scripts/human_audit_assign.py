"""Assign the frozen 960-turn audit sample to annotators and write BLIND per-annotator sheets.

    .venv/bin/python scripts/human_audit_assign.py --out human_audit/assignment

Implements the deterministic partition of `docs/HUMAN_AUDIT_PROTOCOL.md` section 2, which the
workbook exporter deliberately left out, so the audit can actually be run:

  * Shared set  - relative indices 0, 4, 8, 12, 16 of every 20-turn cell (48 x 5 = 240 turns),
                  annotated independently by BOTH annotators, for inter-annotator agreement.
  * Set A / B   - the remaining 15 per cell, 8/7 in even-numbered cells and 7/8 in odd-numbered
                  ones, so each annotator receives exactly 360 single-annotated turns.
  * Repeats     - the sampler's own seeded 10 % draw (96 turns), shown again in a different
                  position for intra-annotator consistency. Each repeat goes to an annotator who
                  already has that turn; shared repeats get one owner.

Blinding: every item on a sheet carries an opaque sequential id in one id space, so a repeat is
indistinguishable from a first showing. The mapping back to the benchmark, and which items are
repeats, is written to a separate ``*_key_PRIVATE.csv`` that must never be given to an annotator.

Everything is derived from the frozen dataset with the protocol's seed, so the assignment is
reproducible and contains NO labels and NO annotations. Gold stays in `gold_key.csv`, which must
never be given to an annotator. Refuses to overwrite existing files.
"""

import argparse
import csv
import random
import sys
from pathlib import Path

from missionstate.dataset import read_dialogues
from missionstate.dataset.human_audit import CHECKLIST, sample_for_audit

SHARED_RELATIVE_INDICES = (0, 4, 8, 12, 16)
PER_CELL = 20
ANNOTATORS = ("annotator_1", "annotator_2")
BLIND_COLUMNS = ["item_id", "dialogue_history_before", "utterance"]


def partition(cell_index: int, relative_index: int) -> str:
    """Set membership of one sampled turn: ``shared``, ``A`` or ``B``."""
    if relative_index in SHARED_RELATIVE_INDICES:
        return "shared"
    rank = [i for i in range(PER_CELL) if i not in SHARED_RELATIVE_INDICES].index(relative_index)
    a_first = cell_index % 2 == 0  # even cells give the extra turn to Set A, odd cells to Set B
    return "A" if rank < (8 if a_first else 7) else "B"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, default=Path("data/processed/final_v1/dialogues.jsonl"))
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=0, help="protocol sampling seed")
    ap.add_argument("--shuffle-seed", type=int, default=20261128, help="per-annotator sheet order")
    a = ap.parse_args()

    dialogues = read_dialogues(a.data)
    sample = sample_for_audit(dialogues, seed=a.seed)
    if len(sample.items) != PER_CELL * len(sample.cells):
        print(
            f"refusing: {len(sample.items)} sampled turns is not {PER_CELL} per cell "
            f"across {len(sample.cells)} cells; the protocol's partition does not apply",
            file=sys.stderr,
        )
        return 1
    by_id = {d.dialogue_id: d for d in dialogues}
    family_split = {
        ex.example_id: (by_id[ex.dialogue_id].scenario.scenario_family, ex.split.value)
        for ex in sample.items
    }

    rows = []
    for index, ex in enumerate(sample.items):
        cell_index, relative_index = divmod(index, PER_CELL)
        where = partition(cell_index, relative_index)
        family, split = family_split[ex.example_id]
        rows.append({
            "export_index": index + 1, "example_id": ex.example_id,
            "dialogue_id": ex.dialogue_id, "turn_id": ex.turn_id,
            "family": family, "split": split, "cell_index": cell_index,
            "relative_index": relative_index, "set": where,
            "annotators": ";".join(ANNOTATORS) if where == "shared"
            else ANNOTATORS[0] if where == "A" else ANNOTATORS[1],
        })  # fmt: skip
    by_example = {r["example_id"]: r for r in rows}

    # Repeats: the sampler's own seeded draw, each given to an annotator who already has the turn.
    for position, ex in enumerate(sample.repeats):
        row = by_example[ex.example_id]
        owner = (
            ANNOTATORS[position % 2] if row["set"] == "shared"
            else ANNOTATORS[0] if row["set"] == "A" else ANNOTATORS[1]
        )  # fmt: skip
        row["repeat_id"] = f"R{position + 1:03d}"
        row["repeat_owner"] = owner
    for row in rows:
        row.setdefault("repeat_id", "")
        row.setdefault("repeat_owner", "")

    a.out.mkdir(parents=True, exist_ok=True)
    targets = (
        [a.out / "assignment.csv"]
        + [a.out / f"{n}.csv" for n in ANNOTATORS]
        + [a.out / f"{n}_key_PRIVATE.csv" for n in ANNOTATORS]
    )
    existing = [t for t in targets if t.exists()]
    if existing:
        print(f"refusing to overwrite: {', '.join(str(t) for t in existing)}", file=sys.stderr)
        return 1

    with (a.out / "assignment.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    history = {}
    for ex in sample.items:
        d = by_id[ex.dialogue_id]
        history[ex.example_id] = " | ".join(
            f"[{t.turn_id}] {t.realization.utterance}" for t in d.turns if t.turn_id < ex.turn_id
        )
    utterance = {ex.example_id: ex.realization.utterance for ex in sample.items}
    qcols = [q for q, _ in CHECKLIST]
    counts = {}
    for annotator in ANNOTATORS:
        sheet = [
            {"example_id": r["example_id"], "showing": "primary"}
            for r in rows
            if annotator in r["annotators"].split(";")
        ]
        sheet += [
            {"example_id": r["example_id"], "showing": "repeat"}
            for r in rows
            if r["repeat_owner"] == annotator
        ]
        random.Random(f"{a.shuffle_seed}:{annotator}").shuffle(sheet)
        # One opaque id space: a repeat must not be recognisable as one.
        for position, item in enumerate(sheet, 1):
            item["item_id"] = f"{annotator.replace('annotator_', 'A')}-{position:03d}"
        counts[annotator] = {
            "primary": sum(1 for s in sheet if s["showing"] == "primary"),
            "repeats": sum(1 for s in sheet if s["showing"] == "repeat"),
        }
        with (a.out / f"{annotator}.csv").open("w", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow([*BLIND_COLUMNS, *qcols, "independent_operation",
                             "independent_target", "notes"])  # fmt: skip
            for item in sheet:
                writer.writerow([
                    item["item_id"], history[item["example_id"]], utterance[item["example_id"]],
                    *[""] * (len(qcols) + 3),
                ])  # fmt: skip
        with (a.out / f"{annotator}_key_PRIVATE.csv").open("w", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(["item_id", "example_id", "showing"])
            for item in sheet:
                writer.writerow([item["item_id"], item["example_id"], item["showing"]])

    sizes = {w: sum(1 for r in rows if r["set"] == w) for w in ("A", "B", "shared")}
    print(f"cells {len(sample.cells)} x {PER_CELL} = {len(rows)} turns")
    print(f"  Set A {sizes['A']}  Set B {sizes['B']}  Shared {sizes['shared']}  repeats {len(sample.repeats)}")
    for annotator, c in counts.items():
        print(f"  {annotator}: {c['primary']} primary + {c['repeats']} blind repeats = {c['primary'] + c['repeats']}")
    print(f"wrote {a.out}/assignment.csv and blind sheets. NO labels were written.")
    print("  keep gold_key.csv AND *_key_PRIVATE.csv away from annotators.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
