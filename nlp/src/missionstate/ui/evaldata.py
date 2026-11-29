"""Read-only loaders for frozen datasets and saved evaluation runs. Nothing is computed here
beyond reading files; missing files yield ``None`` / empty lists so the UI can say so."""

import json
import os
from pathlib import Path
from typing import Any

ROOT = Path(os.environ.get("MISSIONSTATE_ROOT", Path(__file__).resolve().parents[3]))


def _load(path: Path) -> Any | None:
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def list_runs() -> list[dict[str, Any]]:
    """Every run directory; ``metrics`` is None when the run produced none (incomplete)."""
    out = []
    for d in sorted((ROOT / "experiments" / "runs").glob("*")):
        if not d.is_dir():
            continue
        cfg = _load(d / "config.json") or {}
        cfg.pop("dialogue_ids", None)
        out.append({"run_id": d.name, "dir": str(d), "config": cfg, "metrics": _load(d / "metrics.json")})
    return out


def load_manifest(rel_path: str | None) -> dict[str, Any] | None:
    if not rel_path:
        return None
    return _load(ROOT / rel_path / "manifest.json")


def load_predictions(run_dir: str) -> list[dict[str, Any]]:
    p = Path(run_dir) / "predictions.jsonl"
    try:
        return [json.loads(line) for line in p.read_text().splitlines() if line.strip()]
    except (OSError, ValueError):
        return []
