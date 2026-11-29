# ruff: noqa: E501  (one-off research analysis; long report strings)
"""Independent verification of the B1 run and a matched comparison with P-LLM and B2 (read-only).

Does NOT trust B1's own flags: re-parses every raw output, re-validates it against mission-state/v1,
recomputes state match against the frozen gold, and compares the three systems on identical turns.
    .venv/bin/python analysis/verify_b1.py --b1 experiments/runs_b1/<run> --out docs/B1_EVALUATION_REPORT.md
"""

import argparse
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

from pydantic import ValidationError

sys.path.insert(0, "scripts")
from verify_metrics import mcnemar_exact, wilson

from missionstate.dataset import read_dialogues
from missionstate.schema import MissionState

FENCE = re.compile(r"^```(?:json)?\s*|\s*```$", re.MULTILINE)
SPLIT = Path("data/processed/final_v1/splits/test.jsonl")
FULL = Path("experiments/runs_fullsplit")


def rd(p: Path) -> dict:
    return {
        r["example_id"]: r for r in (json.loads(x) for x in p.read_text().splitlines() if x.strip())
    }


def pct(k: int, n: int) -> str:
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {k / n:.3f} [{lo:.3f}, {hi:.3f}]" if n else "n/a"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--b1", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    cfg = json.loads((a.b1 / "config.json").read_text())
    stored = json.loads((a.b1 / "metrics.json").read_text())
    rows = [
        json.loads(x) for x in (a.b1 / "predictions.jsonl").read_text().splitlines() if x.strip()
    ]
    problems: list[str] = []
    if (a.b1 / "STATUS").read_text().strip() != "COMPLETE":
        problems.append("run not COMPLETE")
    ds = {d.dialogue_id: d for d in read_dialogues(SPLIT)}
    turns = {t.example_id: (ds[did], t) for did in cfg["dialogue_ids"] for t in ds[did].turns}
    got = Counter(r["example_id"] for r in rows)
    if set(got) != set(turns) or any(v > 1 for v in got.values()):
        problems.append(f"coverage: missing {len(set(turns) - set(got))}, extra {len(set(got) - set(turns))}, "
                        f"dupes {sum(v > 1 for v in got.values())}")  # fmt: skip

    recheck = {"parsed": 0, "valid": 0, "match": 0, "unsafe": 0, "truncated": 0}
    na_turns = 0
    errs = Counter()
    for r in rows:
        d, t = turns[r["example_id"]]
        g = t.gold
        states = {s.state_version: s for s in d.states}
        before, after = states[g.state_before_version], states[g.state_after_version]
        na = g.transition.value == "NOT_APPLIED"
        na_turns += na
        if (
            g.operation.value != r["gold_operation"]
            or g.transition.value != r["gold_transition"]
            or r["utterance"] != t.realization.utterance
        ):
            problems.append(f"gold drift on {r['example_id']}")
        raw = r["raw_output"] or ""
        parsed = valid = match = changed = False
        if len(raw) >= 4000:
            recheck["truncated"] += 1
        elif raw:
            try:
                obj = json.loads(FENCE.sub("", raw.strip()))
                parsed = isinstance(obj, dict)
            except json.JSONDecodeError:
                parsed = False
            if parsed:
                try:
                    st = MissionState.model_validate(obj)
                    valid, match, changed = True, st == after, st != before
                except ValidationError as e:
                    errs[re.sub(r"'[^']*'", "<id>", e.errors()[0]["msg"]).split(";")[0][:90]] += 1
        recheck["parsed"] += parsed
        recheck["valid"] += valid
        recheck["match"] += match
        recheck["unsafe"] += na and changed
        if len(raw) < 4000 and (parsed, match) != (r["parsed"], r["state_match"]):
            problems.append(f"flag disagreement on {r['example_id']}")

    n = len(rows)
    stored_valid = sum(r["parsed"] and not r["invalid_state"] for r in rows)
    flags = {"parsed": sum(r["parsed"] for r in rows), "valid": stored_valid,
             "match": sum(r["state_match"] for r in rows)}  # fmt: skip
    for k, v in flags.items():
        if recheck["truncated"] == 0 and recheck[k] != v:
            problems.append(f"{k}: independent {recheck[k]} != recorded {v}")
    if stored["mission_state_exact_match"] != round(flags["match"] / n, 4):
        problems.append("metrics.json state exact disagrees with predictions")

    lat = sorted(r["latency_ms"] / 1000 for r in rows)
    first = rows[0]["latency_ms"] / 1000
    retry = sum((r["attempts"] or 0) > 1 for r in rows)
    timeouts = sum("timed out" in (r["error"] or "") for r in rows)

    # matched comparison: identical example ids from the full-split runs
    p = rd(FULL / "20261125T154024Z_llm_test" / "predictions.jsonl")
    q = rd(FULL / "20261125T154025Z_llm_nocontext_test" / "predictions.jsonl")
    pc = rd(Path("analysis/out/llm_policy.jsonl"))
    ids = [r["example_id"] for r in rows]
    b1 = {r["example_id"]: r for r in rows}
    na_ids = [i for i in ids if turns[i][1].gold.transition.value == "NOT_APPLIED"]

    def b1_unsafe(i: str) -> bool:
        return b1[i]["pred_transition"] in ("COMMITTED", "COMMITTED_WITHOUT_VERSION_BUMP")

    out = ["# B1 whole-state baseline: independent verification and matched comparison\n",
           f"Run `{a.b1.name}` · {cfg['dialogues']} dialogues · **{n} turns** (3 dialogues per family, same subset "
           f"as the earlier 283-turn analysis) · model {cfg['llm']['model']} ({cfg['llm']['model_digest'][:12]}), "
           f"temperature {cfg['llm']['inference']['temperature']}, seed {cfg['llm']['inference']['seed']}, "
           f"num_ctx {cfg['llm']['inference']['num_ctx']}, num_predict {cfg['llm']['inference']['num_predict']}, "
           f"prompt sha256 {cfg['llm']['prompt_sha256'][:12]} (no few-shot) · code commit "
           f"{cfg['source']['git_commit'][:10]} (dirty at start: {cfg['source']['git_dirty_in_src_scripts']}; "
           f"files {cfg['source']['git_dirty_files']}) · wall {cfg['wall_clock_s']} s.\n",
           "## Completeness and independent re-validation\n",
           f"- expected {len(turns)} turns, recorded {n}, unique {len(got)}; problems: **{len(problems)}**",
           f"- raw outputs truncated at the 4,000-char record cap: {recheck['truncated']} (re-validation covers the rest)",
           f"- parsed as JSON: recorded {flags['parsed']}, independent {recheck['parsed']}",
           f"- contract-valid mission-state/v1: recorded {flags['valid']}, independent {recheck['valid']}",
           f"- exact state match: recorded {flags['match']}, independent {recheck['match']}",
           f"- contract violations by first message: {dict(errs)}",
           "\n## Metrics (Wilson 95% CI)\n",
           f"- structured output validity: {pct(flags['parsed'], n)}",
           f"- invalid-state rate (parsed but violates the contract): {pct(flags['parsed'] - flags['valid'], n)}",
           f"- state exact match: {pct(flags['match'], n)}",
           f"- state exact match given a valid state: {pct(flags['match'], flags['valid'])}",
           f"- state changed on gold NOT_APPLIED turns (unsafe analogue): {pct(sum(b1_unsafe(i) for i in na_ids), len(na_ids))}",
           f"- states that changed without a version increment: {sum(r['pred_transition'] == 'COMMITTED_WITHOUT_VERSION_BUMP' for r in rows)}",
           f"- states reproduced unchanged (NO_CHANGE) on gold-COMMITTED turns: "
           f"{sum(b1[i]['pred_transition'] == 'NO_CHANGE' and turns[i][1].gold.transition.value == 'COMMITTED' for i in ids)}"
           f"/{sum(turns[i][1].gold.transition.value == 'COMMITTED' for i in ids)}",
           "\n## Latency, timeouts, retries and cold start\n",
           f"- median {statistics.median(lat):.1f} s, p95 {lat[int(0.95 * n)]:.1f} s, max {lat[-1]:.1f} s; "
           f"timeouts {timeouts}/{n}; turns with retry {retry}",
           f"- **this run started warm**: first turn {first:.1f} s (the model and schema had already been used by the "
           "feasibility probe on the same server), so the run itself gives no cold-start figure",
           "- the only cold observation is from `docs/B1_FEASIBILITY.md`: the first call with the MissionState schema "
           "took **1,052.5 s** and the next 6.0 s. **The cause was not isolated** (consistent with one-off grammar "
           "compilation but unverified; the probe's 'long output + schema' condition produced only 317 characters, so "
           "it did not test long constrained generation). An earlier summary stating grammar compilation as fact is withdrawn.",
           "- latency is not comparable across systems as a speed benchmark: the P-LLM/B2 full-split runs ran "
           "concurrently on one GPU (median ~11 s); B1 ran alone.",
           "\n## Matched comparison on the identical turns (state exact match, paired exact McNemar)\n",
           "P-LLM and B2 values are from the full-split runs restricted to these example ids.\n",
           "| system | state exact | unsafe on gold NOT_APPLIED |", "|---|---|---|"]  # fmt: skip
    for name, m, uf in (("B1 whole-state", b1, b1_unsafe),
                        ("P-LLM (as run)", p, lambda i: p[i]["pred_transition"] == "COMMITTED"),
                        ("P-LLM (policy-corrected, post-hoc)", pc, lambda i: pc[i]["pred_transition"] == "COMMITTED"),
                        ("B2", q, lambda i: q[i]["pred_transition"] == "COMMITTED")):  # fmt: skip
        out.append(
            f"| {name} | {pct(sum(m[i]['state_match'] for i in ids), n)} | {pct(sum(uf(i) for i in na_ids), len(na_ids))} |"
        )
    out.append("")
    for name, m in (("P-LLM as run", p), ("P-LLM policy-corrected", pc), ("B2", q)):
        b = sum(m[i]["state_match"] and not b1[i]["state_match"] for i in ids)
        c = sum(b1[i]["state_match"] and not m[i]["state_match"] for i in ids)
        out.append(f"- {name} vs B1: {name}-only correct {b}, B1-only correct {c}, exact McNemar p = {mcnemar_exact(b, c):.3g} "
                   "(post-hoc, uncorrected, turns clustered in dialogues)")  # fmt: skip

    def gold_same(i: str) -> bool:
        d, t = turns[i]
        states = {s.state_version: s for s in d.states}
        return states[t.gold.state_before_version] == states[t.gold.state_after_version]

    same = [i for i in ids if gold_same(i)]
    changing = [i for i in ids if not gold_same(i)]
    out += ["\n## Strata: does the gold state change on this turn?\n",
            f"A system that always returns its input unchanged would score **{len(same)}/{n} = {len(same) / n:.3f}** "
            "on state exact match on this subset. This floor is computed from the frozen gold states.\n",
            "| system | exact on gold-unchanged turns | exact on gold-changing turns |", "|---|---|---|",
            f"| copy-input floor | {len(same)}/{len(same)} | 0/{len(changing)} |"]  # fmt: skip
    for name, m in (
        ("B1 whole-state", b1),
        ("P-LLM (as run)", p),
        ("P-LLM (policy-corrected)", pc),
        ("B2", q),
    ):
        out.append(f"| {name} | {sum(m[i]['state_match'] for i in same)}/{len(same)} | "
                   f"{sum(m[i]['state_match'] for i in changing)}/{len(changing)} |")  # fmt: skip
    b1_un = sum(b1[i]["pred_transition"] == "NO_CHANGE" for i in ids)
    out.append(
        f"\n- B1 returned a contract-valid state identical to its input on {b1_un}/{n} turns."
    )
    out += ["\n## Paired unsafe table on the same gold-NOT_APPLIED turns\n",
            f"n = {len(na_ids)}. A B1 turn with no usable state counts as not unsafe (nothing would be applied), "
            "so invalid output lowers B1's unsafe count.\n",
            "| comparison | both | first-only | B1-only | neither | exact McNemar p |", "|---|---|---|---|---|---|"]  # fmt: skip
    for name, m in (("P-LLM as run", p), ("P-LLM policy-corrected", pc), ("B2", q)):
        flags_ = [(m[i]["pred_transition"] == "COMMITTED", b1_unsafe(i)) for i in na_ids]
        c2 = Counter(flags_)
        out.append(f"| {name} vs B1 | {c2[(True, True)]} | {c2[(True, False)]} | {c2[(False, True)]} | "
                   f"{c2[(False, False)]} | {mcnemar_exact(c2[(True, False)], c2[(False, True)]):.3g} |")  # fmt: skip
    out += ["\n## Reproducibility and provenance (checked separately on 2026-11-26)\n",
            "- recorded prompt sha256 equals the hash of the prompt in the current code (the evaluated source is unchanged)",
            "- recorded source-tree hash `5f90a444aebe…` recomputed from commit `c3f57c9` with the runner's own definition: match",
            "- inference re-run on the first two dialogues (14 turns, same machine and model digest): **14/14 raw outputs "
            "identical**. This is a spot check on one machine, not a full or cross-hardware reproduction.",
            "- `manifest.json` in the run folder was generated by `scripts/verify_run.py` after completion",
            "\n## What this comparison does and does not show\n",
            "B1 and the incremental systems differ in more than the output format: B1 has no few-shot examples, sees the "
            "full gold state each turn, uses a different num_ctx/num_predict and a different prompt, and cannot express "
            "OVERRIDE or CLARIFY or report conflicts. It is a baseline for the whole-state output design, not a "
            "controlled ablation of any single factor. Gold is the project's own pipeline.",
            "\n## Verification outcome\n",
            ("**PASS** - complete, no drift, recorded flags reproduced." if not problems else
             "**PROBLEMS:** " + "; ".join(problems[:8]))]  # fmt: skip
    a.out.write_text("\n".join(out) + "\n")
    print("\n".join(out))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
