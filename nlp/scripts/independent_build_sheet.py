"""Turn collected human dialogues into blind annotation sheets (one per annotator).

    .venv/bin/python scripts/independent_build_sheet.py --annotators A1 A2

Reads every `independent/collected/*.csv` (skipping the format example), and writes
`independent/annotation/<annotator>.csv` containing, per turn, the dialogue history BEFORE that turn
and the utterance, plus empty label columns. Annotators never see system output or each other's work.
Turn order within a dialogue is preserved (context matters); dialogues are presented in a per-annotator
seeded shuffle so that annotator fatigue does not line up across sheets.
"""

import argparse
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLLECTED = ROOT / "independent" / "collected"
OUT = ROOT / "independent" / "annotation"
SCHEMA = json.loads((ROOT / "independent" / "schema.json").read_text())
LABELS = list(SCHEMA["annotation_columns"])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--annotators", nargs="+", required=True)
    ap.add_argument("--seed", type=int, default=20260922)
    a = ap.parse_args()

    rows: list[dict[str, str]] = []
    for f in sorted(COLLECTED.glob("*.csv")):
        if "EXAMPLE_FORMAT_ONLY" in f.name:
            continue
        with f.open(newline="") as fh:
            for r in csv.DictReader(fh):
                r["contributor_id"] = f.stem
                rows.append(r)
    if not rows:
        print(f"No collected dialogues in {COLLECTED}. Nothing to build "
              "(this is expected until contributors have written data).", file=sys.stderr)  # fmt: skip
        return 1

    by_dialogue: dict[str, list[dict[str, str]]] = defaultdict(list)
    for r in rows:
        by_dialogue[r["dialogue_id"]].append(r)
    for turns in by_dialogue.values():
        turns.sort(key=lambda r: int(r["turn_id"]))

    OUT.mkdir(parents=True, exist_ok=True)
    for ann in a.annotators:
        order = sorted(by_dialogue)
        random.Random(f"{a.seed}:{ann}").shuffle(order)
        path = OUT / f"{ann}.csv"
        if path.exists():
            print(f"refusing to overwrite {path}", file=sys.stderr)
            return 1
        with path.open("w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(
                ["annotator_id", "dialogue_id", "turn_id", "history_before", "utterance", *LABELS]
            )
            for did in order:
                turns = by_dialogue[did]
                for i, t in enumerate(turns):
                    hist = " | ".join(f"[{x['turn_id']}] {x['utterance']}" for x in turns[:i])
                    w.writerow(
                        [ann, did, t["turn_id"], hist, t["utterance"], *([""] * len(LABELS))]
                    )
        print(f"wrote {path} ({len(rows)} turns)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
