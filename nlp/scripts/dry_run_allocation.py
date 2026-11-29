"""Allocate every first turn of a schedule WITHOUT building dialogues (DEC-051 dry run).

    uv run python scripts/dry_run_allocation.py --seed 20260922 --dialogues 1260 \
        --schedule weighted --enumerate --out docs/DATASET_ALLOCATION_DRY_RUN.md

``--enumerate`` realizes every candidate of every pool to report exact post-dedup
capacity (slow for large pools). Exit status 1 if any pool FAILS.
"""

import argparse
import sys
from pathlib import Path

from missionstate.dataset.allocation import dry_run, dry_run_markdown
from missionstate.dataset.generator import FAMILIES
from missionstate.dataset.scaling import weighted_schedule


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--dialogues", type=int, required=True)
    ap.add_argument("--schedule", choices=("uniform", "weighted"), default="weighted")
    ap.add_argument("--enumerate", action="store_true")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    schedule = FAMILIES if args.schedule == "uniform" else weighted_schedule()
    d = dry_run(args.seed, args.dialogues, schedule, enumerate_all=args.enumerate, progress=print)
    text = dry_run_markdown(d)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")
    print(text)
    if not d.ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
