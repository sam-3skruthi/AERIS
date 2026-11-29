"""JSONL persistence for dialogue records (one dialogue per line) and manifests."""

import json
from pathlib import Path

from missionstate.dataset.schema import DatasetManifest, DialogueRecord


def write_dialogues(records: list[DialogueRecord], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for r in records:
            fh.write(r.model_dump_json() + "\n")


def read_dialogues(path: Path) -> list[DialogueRecord]:
    with path.open(encoding="utf-8") as fh:
        return [DialogueRecord.model_validate_json(line) for line in fh if line.strip()]


def write_manifest(m: DatasetManifest, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(m.model_dump(mode="json"), indent=2) + "\n", encoding="utf-8")
