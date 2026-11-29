"""Run one evaluation system on a dataset split; writes experiments/runs/<run_id>/*.

    .venv/bin/python scripts/run_eval.py --system rules --split test
    .venv/bin/python scripts/run_eval.py --system llm --split test --per-family 3
Systems: rules (P-rules), rules_nocontext (B0), rules_novalidation (ablation A1),
         llm (P-LLM), llm_nocontext (B2-ctx). Never regenerates or modifies the dataset.
"""

import argparse
import hashlib
import json
import platform
import sys
import time
from collections import Counter, defaultdict
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path

from missionstate import __version__
from missionstate.dataset import read_dialogues
from missionstate.evaluation.runner import SystemSpec, compute_metrics, run_system
from missionstate.parsing import RuleBasedInterpreter

DATA = Path("data/processed/final_v1")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_provenance() -> dict:  # type: ignore[type-arg]
    """Known (git) + computed (content hash of src/ and scripts/run_eval.py) provenance."""
    import subprocess

    def git(*args: str) -> str | None:
        try:
            r = subprocess.run(["git", *args], capture_output=True, text=True, check=True)
            return r.stdout.strip()
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None

    h = hashlib.sha256()
    for f in sorted(Path("src").rglob("*.py")):
        h.update(str(f).encode())
        h.update(f.read_bytes())
    dirty = git("status", "--porcelain", "--", "src", "scripts", "pyproject.toml", "uv.lock")
    return {
        "git_commit": git("rev-parse", "HEAD"),
        "git_dirty_in_src_scripts": bool(dirty) if dirty is not None else None,
        "git_dirty_files": dirty.splitlines()[:20] if dirty else [],
        "src_tree_sha256": h.hexdigest(),
        "provenance_level": "KNOWN (git commit + content hash)"
        if git("rev-parse", "HEAD")
        else "UNAVAILABLE",
    }


def select(dialogues, per_family):  # type: ignore[no-untyped-def]
    """Deterministic stratified subset: first N dialogues (by id) of each scenario family."""
    if per_family <= 0:
        return list(dialogues)
    by: dict[str, list] = defaultdict(list)  # type: ignore[type-arg]
    for d in sorted(dialogues, key=lambda x: x.dialogue_id):
        by[d.scenario.scenario_family].append(d)
    return [d for fam in sorted(by) for d in by[fam][:per_family]]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--system", required=True,
                    choices=["rules", "rules_nocontext", "rules_novalidation", "llm", "llm_nocontext"])  # fmt: skip
    ap.add_argument("--split", default="test", choices=["train", "dev", "test"])
    ap.add_argument("--per-family", type=int, default=0, help="0 = whole split")
    ap.add_argument("--out", type=Path, default=Path("experiments/runs"))
    ap.add_argument(
        "--prompt", default="v2", choices=["v1", "v2"], help="LLM few-shot prompt version"
    )
    ap.add_argument("--model", default=None, help="Ollama model (default env/qwen3:4b)")
    ap.add_argument("--seed", type=int, default=None, help="Ollama sampling seed")
    a = ap.parse_args()

    provenance_at_start = (
        source_provenance()
    )  # captured BEFORE the run (later edits must not leak in)
    meta: dict = {"system_id": a.system}  # type: ignore[type-arg]
    if a.system.startswith("llm"):
        import httpx

        from missionstate.parsing.ollama import (
            OllamaConfig,
            ollama_interpreter,
            prompt_fingerprint,
        )

        cfg = OllamaConfig()
        if a.model:
            cfg.model = a.model
        if a.seed is not None:
            cfg.seed = a.seed
        show = httpx.post(f"{cfg.host}/api/show", json={"model": cfg.model}, timeout=30).json()
        tags = httpx.get(f"{cfg.host}/api/tags", timeout=30).json()["models"]
        digest = next((m["digest"] for m in tags if m["name"] == cfg.model), None)
        interp = ollama_interpreter(cfg, prompt=a.prompt)
        meta["llm"] = {
            "provider": "ollama", "model": cfg.model, "model_digest": digest,
            "details": show.get("details"), "inference": asdict(cfg) | {"format": "json_schema(TurnSemantic)", "think": False, "max_attempts": 2},
            "prompt": f"missionstate.parsing.ollama prompt {a.prompt}",
            "prompt_version": a.prompt,
            "prompt_sha256": prompt_fingerprint(a.prompt),
        }  # fmt: skip
    else:
        interp = RuleBasedInterpreter()
    spec = {
        "rules": SystemSpec("P-rules", interp, True, True, "rule interpreter + full deterministic pipeline"),
        "rules_nocontext": SystemSpec("B0-rules-nocontext", interp, False, True, "rule interpreter, no history/salience/pending"),
        "rules_novalidation": SystemSpec("A1-rules-novalidation", interp, True, False, "ablation: validator removed (engine structural checks only)"),
        "llm": SystemSpec("P-LLM", interp, True, True, "LLM interpreter + full deterministic pipeline (proposed)"),
        "llm_nocontext": SystemSpec("B2-LLM-nocontext", interp, False, True, "same LLM, utterance only; resolver without history"),
    }[a.system]  # fmt: skip

    dialogues = select(read_dialogues(DATA / "splits" / f"{a.split}.jsonl"), a.per_family)
    turns = sum(len(d.turns) for d in dialogues)
    run_id = f"{datetime.now(UTC):%Y%m%dT%H%M%SZ}_{a.system}_{a.split}"
    out = a.out / run_id
    out.mkdir(parents=True, exist_ok=False)
    print(f"{run_id}: {len(dialogues)} dialogues, {turns} turns", flush=True)
    t0 = time.time()
    # Stream predictions to disk so an interrupted long run still leaves usable raw records.
    pred_file = (out / "predictions.jsonl").open("w")
    (out / "STATUS").write_text("RUNNING - predictions.jsonl is being written incrementally\n")
    (out / "config.json").write_text(
        json.dumps(
            {
                "run_id": run_id,
                "system": spec.name,
                "system_id": a.system,
                "status": "RUNNING",
                "split": a.split,
                "per_family_subset": a.per_family or "whole split",
                "dialogues": len(dialogues),
                "turns": turns,
                "source": provenance_at_start,
                **meta,
            },
            indent=2,
        )
    )
    try:
        preds = run_system(
            spec,
            dialogues,
            progress=lambda n: print(f"  {n}/{len(dialogues)}", flush=True) if n % 5 == 0 else None,
            on_prediction=lambda p: (
                pred_file.write(json.dumps(asdict(p)) + "\n"),
                pred_file.flush(),
            ),
        )
    finally:
        pred_file.close()
    wall = time.time() - t0
    metrics = compute_metrics(preds)
    config = {
        "run_id": run_id, "system": spec.name, "description": spec.description, "split": a.split,
        "per_family_subset": a.per_family or "whole split", "dialogues": len(dialogues), "turns": turns,
        "dialogue_ids": [d.dialogue_id for d in dialogues],
        "dataset": {"path": str(DATA), "manifest_sha256": sha(DATA / "manifest.json"),
                    "split_sha256": sha(DATA / "splits" / f"{a.split}.jsonl"),
                    "dialogues_sha256": sha(DATA / "dialogues.jsonl")},  # fmt: skip
        "protocol": "per-turn, state resynced to gold after every turn (errors do not cascade)",
        "gold_caveat": "gold is produced by the project's own deterministic pipeline; not human accuracy",
        "source": provenance_at_start,
        "resolver": "ContextResolver(strict_salience=False) (dataset-gold policy)",
        "validator_policy": "recorded per dialogue",
        "validator_policy_turn_counts": dict(Counter(str(p.validator_policy) for p in preds)),
        "missionstate_version": __version__,
        "python": platform.python_version(), "platform": platform.platform(),
        "started_utc": datetime.fromtimestamp(t0, UTC).isoformat(), "wall_clock_s": round(wall, 1),
        **meta,
    }  # fmt: skip
    (out / "config.json").write_text(json.dumps(config, indent=2))
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2))
    (out / "STATUS").write_text("COMPLETE\n")
    print(
        json.dumps(
            {
                k: v
                for k, v in metrics.items()
                if not isinstance(v, dict) or k in ("conflict_detection_micro",)
            },
            indent=1,
        )
    )
    print("wrote", out)


if __name__ == "__main__":
    sys.exit(main())
