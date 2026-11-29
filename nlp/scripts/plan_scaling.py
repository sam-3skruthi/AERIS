"""Recompute the scaling plan from a pilot's measured yields and write the report.

    uv run python scripts/plan_scaling.py --data data/frozen/pilot_v7 \\
        --out docs/DATASET_SCALING_PLAN.md
"""

import argparse
from pathlib import Path

from missionstate.dataset import read_dialogues
from missionstate.dataset.scaling import (
    SCALING_ROUNDS,
    measured_yields,
    minimal_rounds,
    plan,
    plan_markdown,
)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--rounds", type=int, default=None)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    yields = measured_yields(read_dialogues(args.data / "dialogues.jsonl"))
    rounds = args.rounds or SCALING_ROUNDS
    p = plan(rounds, yields)
    text = plan_markdown(p)
    text += f"\nMinimal rounds meeting every minimum with this schedule: {minimal_rounds(yields)}\n"
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
