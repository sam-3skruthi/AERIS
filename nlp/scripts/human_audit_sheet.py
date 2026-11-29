"""Write the deterministic human-audit review sheet for a frozen dataset (DEC-047).

    uv run python scripts/human_audit_sheet.py --data data/frozen/pilot_v7 --seed 0 \
        --out data/frozen/pilot_v7/human_audit_sheet.md
"""

import argparse
from pathlib import Path

from missionstate.dataset import read_dialogues
from missionstate.dataset.human_audit import (
    TURNS_PER_FAMILY_SPLIT,
    cells_below_minimum,
    review_sheet_markdown,
    sample_for_audit,
)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--per-cell", type=int, default=TURNS_PER_FAMILY_SPLIT)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    sample = sample_for_audit(
        read_dialogues(args.data / "dialogues.jsonl"), args.seed, args.per_cell
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(review_sheet_markdown(sample), encoding="utf-8")
    short = cells_below_minimum(sample)
    print(f"wrote {args.out}: {sample.size} items, {len(sample.repeats)} repeats")
    if short:
        print(f"cells below {args.per_cell} (pilot-scale, whole cell taken): {len(short)}")


if __name__ == "__main__":
    main()
