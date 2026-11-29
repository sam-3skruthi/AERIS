"""First-turn capacity analysis for a generation schedule (DEC-050 guard).

    uv run python scripts/capacity_report.py --rounds 30 --schedule weighted \
        --samples 300 --out docs/DATASET_CAPACITY.md

Exit status 1 if any (family, split) cell FAILS (capacity < supply).
"""

import argparse
import sys
from pathlib import Path

from missionstate.dataset.capacity import capacity_markdown, capacity_report
from missionstate.dataset.generator import FAMILIES
from missionstate.dataset.scaling import SCALING_ROUNDS, weighted_schedule


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rounds", type=int, default=SCALING_ROUNDS)
    ap.add_argument("--schedule", choices=("uniform", "weighted"), default="weighted")
    ap.add_argument("--samples", type=int, default=0, help="empirical samples per cell (0 = off)")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    schedule = FAMILIES if args.schedule == "uniform" else weighted_schedule()
    rep = capacity_report(args.rounds, schedule, empirical_samples=args.samples)
    text = capacity_markdown(rep)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")
    print(text)
    if not rep.ok or rep.issues:
        sys.exit(1)


if __name__ == "__main__":
    main()
