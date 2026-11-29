"""Completeness check + run manifest for one evaluation run. Independent of the runner's own code.

    .venv/bin/python scripts/verify_run.py --run experiments/runs_fullsplit/<run> [--manifest out.json]

Checks, against the frozen split the run says it used:
  * every intended dialogue and turn is present exactly once (missing / duplicate / extra),
  * every record parses and carries the fields the metrics depend on,
  * failed turns are PRESENT and counted as failures, never absent,
  * the gold fields stored in the prediction match the frozen dataset (no label drift),
  * run status, and whether predictions were truncated by an interrupted run.
Exit code 0 only if the run is complete and internally consistent; 1 otherwise. Nothing is repaired.
"""

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

DATA = Path("data/processed/final_v1")
REQUIRED = ["example_id", "parsed", "gold_operation", "gold_validation", "gold_transition",
            "state_match", "utterance"]  # fmt: skip


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def frozen_turns(split: str) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for line in (DATA / "splits" / f"{split}.jsonl").read_text().splitlines():
        d = json.loads(line)
        for t in d["turns"]:
            out[t["example_id"]] = {
                "dialogue_id": d["dialogue_id"],
                "utterance": t["realization"]["utterance"],
                "gold_operation": t["gold"]["operation"],
                "gold_validation": t["gold"]["resolution"],
                "gold_transition": t["gold"]["transition"],
            }
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", type=Path, required=True)
    ap.add_argument("--manifest", type=Path)
    a = ap.parse_args()
    problems: list[str] = []
    notes: list[str] = []

    cfg_path = a.run / "config.json"
    cfg = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
    has_status = (a.run / "STATUS").exists()
    status = (a.run / "STATUS").read_text().strip() if has_status else "(no STATUS file)"
    has_metrics = (a.run / "metrics.json").exists()
    # Runs made before the STATUS marker existed are complete iff they wrote metrics.json,
    # which the runner only does after the final turn.
    complete = status.startswith("COMPLETE") or (not has_status and has_metrics)
    if not complete:
        problems.append(f"run is not complete (STATUS: {status}, metrics.json: {has_metrics})")
    elif not has_status:
        notes.append("run predates the STATUS marker; completeness inferred from metrics.json")

    raw = (a.run / "predictions.jsonl").read_text().splitlines()
    rows: list[dict[str, Any]] = []
    for i, line in enumerate(raw, 1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as err:
            problems.append(f"predictions.jsonl line {i} is malformed JSON ({err.msg})")
    if raw and not raw[-1].strip().endswith("}"):
        problems.append("last prediction line is truncated (interrupted write)")

    for r in rows:
        missing = [k for k in REQUIRED if k not in r]
        if missing:
            problems.append(f"{r.get('example_id', '?')}: missing fields {missing}")

    split = cfg.get("split", "test")
    expected = frozen_turns(split)
    subset = cfg.get("per_family_subset")
    ids_expected: set[str] | None = None
    if subset in (None, "whole split", 0):
        ids_expected = set(expected)
    elif cfg.get("dialogue_ids"):
        keep = set(cfg["dialogue_ids"])
        ids_expected = {k for k, v in expected.items() if v["dialogue_id"] in keep}
    else:
        notes.append("intended turn set could not be derived (no dialogue_ids in config)")

    got = Counter(r["example_id"] for r in rows)
    dupes = {k: n for k, n in got.items() if n > 1}
    if dupes:
        problems.append(f"duplicate predictions for {len(dupes)} example_ids, e.g. {list(dupes)[:3]}")
    if ids_expected is not None:
        missing_ids = ids_expected - set(got)
        extra_ids = set(got) - ids_expected
        if missing_ids:
            problems.append(f"{len(missing_ids)} intended turns have NO prediction "
                            f"(e.g. {sorted(missing_ids)[:3]})")  # fmt: skip
        if extra_ids:
            problems.append(f"{len(extra_ids)} predictions are not in the intended set "
                            f"(e.g. {sorted(extra_ids)[:3]})")  # fmt: skip
        if cfg.get("turns") and ids_expected and cfg["turns"] != len(ids_expected):
            problems.append(f"config says {cfg['turns']} turns but the frozen split yields "
                            f"{len(ids_expected)} for this subset")  # fmt: skip

    drift = [r["example_id"] for r in rows
             if r["example_id"] in expected
             and (r["gold_operation"] != expected[r["example_id"]]["gold_operation"]
                  or r["gold_validation"] != expected[r["example_id"]]["gold_validation"]
                  or r["gold_transition"] != expected[r["example_id"]]["gold_transition"]
                  or r["utterance"] != expected[r["example_id"]]["utterance"])]  # fmt: skip
    if drift:
        problems.append(f"{len(drift)} predictions disagree with the frozen dataset's gold/utterance "
                        f"(e.g. {drift[:3]}) - label drift")  # fmt: skip

    failed = [r for r in rows if not r.get("parsed")]
    errored = [r for r in rows if r.get("error")]
    notes.append(f"failed (not interpreted) turns present and counted: {len(failed)}")
    notes.append(f"turns carrying an error string: {len(errored)}")
    if ids_expected is not None and len(rows) - len(dupes) < len(ids_expected):
        notes.append("NOTE: fewer records than intended turns - failures must not be read as correct")

    llm = cfg.get("llm") or {}
    manifest = {
        "run_id": cfg.get("run_id", a.run.name),
        "status": status,
        "complete": complete and not problems,
        "system": cfg.get("system"), "system_id": cfg.get("system_id"),
        "split": split, "subset": subset,
        "intended_turns": len(ids_expected) if ids_expected is not None else None,
        "predictions_recorded": len(rows),
        "unique_example_ids": len(got),
        "duplicates": len(dupes),
        "failed_turns_recorded": len(failed),
        "turns_with_error": len(errored),
        "retry_summary": {
            "turns_with_attempts_recorded": sum(r.get("attempts") is not None for r in rows),
            "total_attempts": sum(r.get("attempts") or 0 for r in rows),
            "turns_with_retry": sum((r.get("attempts") or 0) > 1 for r in rows),
            "schema_failures": sum("SchemaViolation" in (r.get("error") or "") for r in rows),
            "provider_failures": sum("ProviderError" in (r.get("error") or "") for r in rows),
        },
        "model": {"name": llm.get("model"), "digest": llm.get("model_digest"),
                  "prompt_version": llm.get("prompt_version"),
                  "prompt_sha256": llm.get("prompt_sha256"),
                  "inference": llm.get("inference")},  # fmt: skip
        "code": cfg.get("source"),
        "dataset": cfg.get("dataset"),
        "started_utc": cfg.get("started_utc"), "wall_clock_s": cfg.get("wall_clock_s"),
        "file_hashes": {f.name: sha(f) for f in sorted(a.run.iterdir()) if f.is_file()},
        "problems": problems,
        "notes": notes,
    }
    print(json.dumps(manifest, indent=2))
    if a.manifest:
        a.manifest.write_text(json.dumps(manifest, indent=2))
    if problems:
        print(f"\nFAILED completeness check: {len(problems)} problem(s).", file=sys.stderr)
        return 1
    print("\nCompleteness check PASSED.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
