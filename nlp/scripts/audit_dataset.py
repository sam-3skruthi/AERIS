"""Write the gold / realization audit chain for a sample of dialogues.

    uv run python scripts/audit_dataset.py --data data/processed/pilot_v2 --sample 12 \
        --out docs/DATASET_PILOT_AUDIT.md
"""

import argparse
from pathlib import Path

from missionstate.dataset import read_dialogues
from missionstate.dataset.audit import audit_markdown


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--sample", type=int, default=12)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    text = audit_markdown(read_dialogues(args.data / "dialogues.jsonl"), args.sample, args.seed)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
