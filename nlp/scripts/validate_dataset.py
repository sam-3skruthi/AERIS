"""Validate a generated dataset and write the automatic report.

uv run python scripts/validate_dataset.py --data data/processed/pilot \
    --report docs/DATASET_PILOT_VALIDATION.md
"""

import argparse
import json
import sys
from pathlib import Path

from missionstate.dataset import DatasetManifest, read_dialogues, report_markdown, validate


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--report", type=Path, default=None)
    args = ap.parse_args()
    manifest_path = args.data / "manifest.json"
    manifest = (
        DatasetManifest.model_validate(json.loads(manifest_path.read_text(encoding="utf-8")))
        if manifest_path.exists()
        else None
    )
    rep = validate(read_dialogues(args.data / "dialogues.jsonl"), manifest)
    text = report_markdown(rep)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(text, encoding="utf-8")
    print(text)
    sys.exit(0 if rep.ok else 1)


if __name__ == "__main__":
    main()
