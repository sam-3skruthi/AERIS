# ruff: noqa: E501  (research run script; long report strings)
"""LIVE Qwen3-4B run on the DEVELOPMENT split, under whichever source tree is on ``PYTHONPATH``.

Why this exists: the strict qualifier rule added in Phase 2 mainly bites on filler words that a
language model puts in fields, and the rule interpreter never produces those. Its real cost could
therefore only be guessed until a model was run on data that was not used to design it. The test
split has been inspected repeatedly; the development split has not.

Calls the model. Every raw reply is kept so the run can be replayed through other source trees
without calling the model again. Each turn is validated with its dialogue's RECORDED policy.

    PYTHONPATH=<tree>/src .venv/bin/python analysis/dev_llm_run.py --system llm --label <name> --out <dir>

This is DEVELOPMENT data from the project's own synthetic benchmark. It is not a held-out result
and not independent human validation.
"""

import argparse
import hashlib
import json
import platform
import subprocess
import tarfile
import time
from dataclasses import asdict, replace
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import missionstate
from missionstate.context import ContextResolver, SessionContext
from missionstate.dataset import read_dialogues
from missionstate.dataset.generator import validator_for
from missionstate.evaluation.runner import SystemSpec, _gold_state, _run_turn
from missionstate.parsing.ollama import OllamaConfig, ollama_interpreter, prompt_fingerprint

SYSTEMS = {"llm": ("P-LLM", True), "llm_nocontext": ("B2-LLM-nocontext", False)}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def counts(rows: list[dict[str, Any]]) -> dict[str, list[int]]:
    not_applied = [r for r in rows if r["gold_transition"] == "NOT_APPLIED"]
    gold_commit = [r for r in rows if r["gold_transition"] == "COMMITTED"]
    committed = [r for r in rows if r["pred_transition"] == "COMMITTED"]
    return {
        "interpreted": [sum(bool(r["parsed"]) for r in rows), len(rows)],
        "state_exact": [sum(bool(r["state_match"]) for r in rows), len(rows)],
        "unsafe_commits": [sum(r["pred_transition"] == "COMMITTED" for r in not_applied), len(not_applied)],
        "wrong_commits": [sum(not r["state_match"] for r in committed), len(committed)],
        "false_rejections": [sum(r["pred_transition"] != "COMMITTED" for r in gold_commit), len(gold_commit)],
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--system", required=True, choices=list(SYSTEMS))
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--split", default="dev", choices=["train", "dev", "test"])
    ap.add_argument("--per-family", type=int, default=0, help="0 = whole split")
    ap.add_argument("--prompt", default="v2", choices=["v1", "v2"])
    a = ap.parse_args()
    if a.split == "test":
        raise SystemExit("refusing: this script is for development data; the test split is frozen")

    import httpx

    cfg = OllamaConfig()
    tags = httpx.get(f"{cfg.host}/api/tags", timeout=30).json()["models"]
    digest = next((m["digest"] for m in tags if m["name"] == cfg.model), None)
    if digest is None:
        raise SystemExit(f"refusing: {cfg.model} is not installed on {cfg.host}")
    show = httpx.post(f"{cfg.host}/api/show", json={"model": cfg.model}, timeout=60).json()

    out = a.out / a.label
    out.mkdir(parents=True, exist_ok=False)  # never overwrites an earlier run
    package = Path(missionstate.__file__).resolve().parent
    files = sorted(package.rglob("*.py"))
    tree = hashlib.sha256()
    for f in files:
        tree.update(str(f.relative_to(package)).encode())
        tree.update(f.read_bytes())
    with tarfile.open(out / "source_snapshot.tar.gz", "w:gz") as tar:
        for f in files:
            tar.add(f, arcname=f"src/missionstate/{f.relative_to(package)}")

    split_path = Path(f"data/processed/final_v1/splits/{a.split}.jsonl")
    dialogues = list(read_dialogues(split_path))
    if a.per_family > 0:
        by_family: dict[str, list[Any]] = {}
        for d in sorted(dialogues, key=lambda x: x.dialogue_id):
            by_family.setdefault(d.scenario.scenario_family, []).append(d)
        dialogues = [d for fam in sorted(by_family) for d in by_family[fam][: a.per_family]]
    turns = sum(len(d.turns) for d in dialogues)
    name, use_context = SYSTEMS[a.system]
    interpreter = ollama_interpreter(cfg, prompt=a.prompt)
    spec = SystemSpec(name, interpreter, use_context, True)

    manifest = {
        "label": a.label, "system": name, "system_id": a.system, "split": a.split,
        "started_utc": datetime.now(UTC).isoformat(), "live_model_calls": True,
        "dialogues": len(dialogues), "turns": turns,
        "per_family_subset": a.per_family or "whole split",
        "llm": {
            "provider": "ollama", "model": cfg.model, "model_digest": digest,
            "details": show.get("details"), "prompt_version": a.prompt,
            "prompt_sha256": prompt_fingerprint(a.prompt),
            "inference": asdict(cfg) | {"format": "json_schema(TurnSemantic)", "think": False, "max_attempts": 2},
        },
        "validator_policy_mode": "recorded per dialogue",
        "resolver": "ContextResolver(strict_salience=False)",
        "protocol": "per turn; state resynced to gold after every turn",
        "repository_head": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
        "source_tree_sha256": tree.hexdigest(),
        "source_snapshot_sha256": sha(out / "source_snapshot.tar.gz"),
        "dataset_version": "mission-dialogue/v2",
        "dataset": {"manifest_sha256": sha(split_path.parents[1] / "manifest.json"), "split_sha256": sha(split_path)},
        "preprocessing": "none (frozen split read as is)",
        "script_sha256": sha(Path(__file__)),
        "python": platform.python_version(), "platform": platform.platform(),
        "caveat": "DEVELOPMENT data, project's own synthetic gold. Not held out, not human validation.",
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    (out / "STATUS").write_text("RUNNING\n")
    print(f"{a.label}: {name} on {a.split}, {len(dialogues)} dialogues / {turns} turns", flush=True)

    resolver = ContextResolver()
    rows: list[dict[str, Any]] = []
    started = time.time()
    with (out / "predictions.jsonl").open("w") as stream:
        for n, d in enumerate(dialogues, 1):
            ctx = SessionContext(state=_gold_state(d, 0))
            for ex in d.turns:
                p, new_ctx = _run_turn(spec, ex, ctx, resolver, validator_for(ex.policy))
                gold_after = _gold_state(d, ex.gold.state_after_version)
                p.state_match = new_ctx.state == gold_after
                row = json.loads(json.dumps(asdict(p)))
                row.setdefault("validator_policy", f"recorded:{ex.policy.priority_policy}")
                rows.append(row)
                stream.write(json.dumps(row) + "\n")
                stream.flush()
                ctx = replace(new_ctx, state=gold_after)
            if n % 10 == 0:
                done = len(rows)
                rate = (time.time() - started) / done
                print(f"  {n}/{len(dialogues)} dialogues, {done}/{turns} turns, "
                      f"{rate:.1f}s/turn, ~{(turns - done) * rate / 60:.0f} min left", flush=True)

    wall = time.time() - started
    summary = {"turns": len(rows), "counts": counts(rows), "wall_clock_s": round(wall, 1)}
    (out / "summary.json").write_text(json.dumps(summary, indent=2))
    manifest["wall_clock_s"] = round(wall, 1)
    manifest["finished_utc"] = datetime.now(UTC).isoformat()
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    (out / "STATUS").write_text("COMPLETE\n")
    print(a.label, {k: f"{v[0]}/{v[1]}" for k, v in summary["counts"].items()}, f"wall {wall / 60:.1f} min")


if __name__ == "__main__":
    main()
