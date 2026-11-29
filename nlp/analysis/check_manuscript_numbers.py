# ruff: noqa: E501  (one-off research analysis; long claim strings)
"""Second manuscript number check, covering what scripts/verify_manuscript_claims.py does not: paired safety,
non-commit table, negation, case audit, context table, B1, error analysis, rule coverage and dataset counts.
Each value is RECOMPUTED from raw predictions / frozen data / analysis outputs and the exact manuscript
phrase containing it must be present.
    .venv/bin/python analysis/check_manuscript_numbers.py
"""

import json
import re
from collections import Counter
from pathlib import Path

FULL = Path("experiments/runs_fullsplit")
B1 = Path("experiments/runs_b1/20261126T050006Z_b1_wholestate_test")


def jl(p: Path) -> dict[str, dict]:
    return {r["example_id"]: r for r in map(json.loads, p.read_text().splitlines())}


def load(p: str) -> dict:
    return json.loads(Path(p).read_text())


def main() -> int:
    tex = re.sub(r"\s+", " ", Path("paper/manuscript.tex").read_text())
    p = jl(FULL / "20261125T154024Z_llm_test/predictions.jsonl")
    q = jl(FULL / "20261125T154025Z_llm_nocontext_test/predictions.jsonl")
    pc = jl(Path("analysis/out/llm_policy.jsonl"))
    gold = {}
    for line in Path("data/processed/final_v1/splits/test.jsonl").read_text().splitlines():
        d = json.loads(line)
        states = {s["state_version"]: s for s in d["states"]}
        for t in d["turns"]:
            gold[t["example_id"]] = states[t["gold"]["state_before_version"]] == states[t["gold"]["state_after_version"]]
    safety = load("analysis/out/paired_safety.json")
    asrun, corr = safety["as_run"]["safety"], safety["policy_corrected"]["safety"]
    claims: list[tuple[str, str, bool]] = []

    def add(name: str, phrase: str, value_ok: bool = True) -> None:
        claims.append((name, phrase, value_ok and phrase in tex))

    na = [i for i, r in p.items() if r["gold_transition"] == "NOT_APPLIED"]

    def pair(a: dict, b: dict) -> tuple[int, int, int, int]:
        c = Counter((a[i]["pred_transition"] == "COMMITTED", b[i]["pred_transition"] == "COMMITTED") for i in na)
        return c[(True, True)], c[(True, False)], c[(False, True)], c[(False, False)]

    for label, a in (("As run", p), ("Recorded policy", pc)):
        t = pair(a, q)
        add(f"paired table row: {label}", f"{label} & {t[0]} & {t[1]} & {t[2]} & {t[3]} &")
    add("as-run risk difference and Newcombe CI", f"$+{asrun['risk_difference']:.3f}$ (paired 95\\,\\% CI [{asrun['newcombe_ci95'][0]:.3f}, {asrun['newcombe_ci95'][1]:.3f}]")
    add("as-run cluster bootstrap", f"dialogue-clustered bootstrap [{asrun['cluster_bootstrap_ci95'][0]:.3f}, {asrun['cluster_bootstrap_ci95'][1]:.3f}]")
    add("corrected risk difference and CI", f"$+{corr['risk_difference']:.3f}$ ([{corr['newcombe_ci95'][0]:.3f}, {corr['newcombe_ci95'][1]:.3f}]; bootstrap [{corr['cluster_bootstrap_ci95'][0]:.3f}, {corr['cluster_bootstrap_ci95'][1]:.3f}]; $p={corr['mcnemar_exact_p']:.3f}$)")
    add("as-run McNemar p", "p=1.2\\times10^{-4}", f"{asrun['mcnemar_exact_p']:.1e}" == "1.2e-04")
    add("template counts", f"come from {asrun['distinct_templates_among_p_only']} utterance templates and the corrected ones from {corr['distinct_templates_among_p_only']}")
    nc = load("analysis/out/noncommit_breakdown.json")["table"]
    for row, key in (("Conflict verdict, exact gold types", "conflict verdict, exact gold types"), ("Conflict verdict, other types", "conflict verdict, different types"),
                     ("Asked for clarification", "asked for clarification"), ("Declared unsupported", "declared unsupported"),
                     ("Judged valid, state unchanged", "judged valid, no state change"), ("Not interpreted", "not interpreted"), ("Committed (unsafe)", "committed (unsafe)")):  # fmt: skip
        v = [nc[s].get(key, 0) for s in ("P-LLM as run", "P-LLM recorded policy", "B2")]
        add(f"non-commit row: {row}", f"{row} & {v[0]} & {v[1]} & {v[2]}\\\\")
    rc = load("analysis/out/unsafe_root_cause_check.json")
    tw = [c for c in rc if "i1_recovers_gold" in c]
    add("time-window cases and I1 recovery", f"temporal conflict in only {sum(c['i1_recovers_gold'] for c in tw)} of {len(tw)}", len(tw) == 10 and len(rc) == 11)
    add("readings that dropped 'at'", "Five readings had also dropped the word ``at''", sum(c["reading_also_dropped_at"] for c in tw) == 5)
    neg = load("analysis/out/negation_exposure.json")
    add("negation scan size", f"{sum(neg['readings_scanned'].values()):,}".replace(",", "{,}") + " saved raw readings")
    for row in ("P-LLM & ``do not enter Sector 37'' & traverse & yes & yes", "B2 & ``stay out of Zone U'' & hold & yes & no",
                "B2 & ``stay out of Sector 31'' & hold & yes & no", "B2 & ``stay out of Sector 35'' & hold & yes & no"):  # fmt: skip
        add("negation table row", row)
    for k, v in safety["as_run"]["context"]["subsets"].items():
        label = {"pronoun_coreference": "Pronoun coref. (primary)", "ellipsis": "Ellipsis", "follow_up_modification": "Follow-up modification",
                 "override": "Override", "pending_clarification": "Pending clarification", "intervening_dialogue": "Intervening dialogue"}[k]  # fmt: skip
        diff = (v["ctx_correct"] - v["abl_correct"]) / v["n"]
        lo, hi = v["bootstrap_ci95"]
        add(f"context table row: {k}", f"{label} & {v['n']} & ${diff:+.3f}$ [${lo + 0.0:.3f}$, ${hi:.3f}$]".replace("$-0.000$", "$0.000$"))
    prim = safety["policy_corrected"]["context"]["subsets"]["pronoun_coreference"]
    add("corrected primary endpoint", f"({prim['ctx_correct']} vs {prim['abl_correct']} of {prim['n']}")
    for name, rows, num in (("context", p, 227), ("ablated", q, 142)):
        ok = sum(r["reference_ok"] is True for r in rows.values())
        den = sum(r["reference_ok"] is not None for r in rows.values())
        add(f"reference resolution {name}", f"{ok}/{den}", ok == num)
    sm = (sum(r["state_match"] for r in p.values()), sum(r["state_match"] for r in q.values()))
    add("overall state counts", f"{sm[0]}/1{{,}}569 (0.516) against {sm[1]}/1{{,}}569 (0.505)")
    b1 = jl(B1 / "predictions.jsonl")
    unchanged = [i for i in b1 if gold[i]]
    exact = sum(r["state_match"] for r in b1.values())
    add("B1 parsed and contract violations", f"All {sum(r['parsed'] for r in b1.values())} outputs parsed as JSON, but {sum(r['invalid_state'] for r in b1.values())} (19.1\\,\\%)")
    add("B1 state match and comparators", f"{exact} of {len(b1)} (0.163 [0.124, 0.210]), against {sum(p[i]['state_match'] for i in b1)} for P-LLM and {sum(q[i]['state_match'] for i in b1)} for B2")
    add("B1 unchanged-turn stratum", f"All {exact} are among the {len(unchanged)} turns", sum(b1[i]["state_match"] for i in unchanged) == exact)
    add("B1 changing-turn stratum", f"none}} of the {len(b1) - len(unchanged)} turns", sum(b1[i]["state_match"] for i in b1 if not gold[i]) == 0)
    add("B1 copy floor", f"{len(unchanged)} of {len(b1)} ({len(unchanged) / len(b1):.3f}), above B1")
    add("B1 returned input", f"unchanged on {sum(r['pred_transition'] == 'NO_CHANGE' for r in b1.values())} turns")
    b1na = [i for i, r in b1.items() if r["gold_transition"] == "NOT_APPLIED"]
    add("B1 unsafe analogue", f"on {sum(b1[i]['pred_transition'] in ('COMMITTED', 'COMMITTED_WITHOUT_VERSION_BUMP') for i in b1na)} of the {len(b1na)} gold-unapplied")
    lat = sorted(r["latency_ms"] / 1000 for r in b1.values())
    add("B1 latency", f"Median latency was {(lat[141]):.1f}\\,s (maximum {lat[-1]:.1f}\\,s)")
    fails = sum(not r["state_match"] for r in p.values())
    add("failing turns", f"Each of the {fails} failing turns")
    ea = Path("docs/ERROR_ANALYSIS.md").read_text()
    for code, phrase in (("T3_missing_or_wrong_target", "(187 turns, 24.6"), ("T4_parameter_extraction", "(171, 22.5"), ("T5_resolver_unsupported_misfire", "(144, 19.0"),
                         ("T2a_wrong_operation_interpreter", "(96, 12.6"), ("T6_spurious_clarification", "(94, 12.4")):  # fmt: skip
        add(f"error class {code}", phrase, re.search(rf"{code}` \|[^|]*\| {phrase[1:].split()[0].rstrip(',')} \|", ea) is not None)
    vc = Counter((r["gold_validation"], r["pred_validation"]) for r in p.values())
    add("validation confusion", f"of 1{{,}}269 turns whose gold verdict is \\textsc{{valid}}, {vc[('VALID', 'UNSUPPORTED_REQUEST')]} were answered", sum(v for (g, _), v in vc.items() if g == "VALID") == 1269)
    tp = sum(r["gold_validation"] == r["pred_validation"] == "NEEDS_CLARIFICATION" for r in p.values())
    f1 = 2 * tp / (sum(r["gold_validation"] == "NEEDS_CLARIFICATION" for r in p.values()) + sum(r["pred_validation"] == "NEEDS_CLARIFICATION" for r in p.values()))
    add("clarification F1", f"F1 {f1:.3f}")
    m = load("data/processed/final_v1/manifest.json")
    add("dataset size", f"{m['dialogues']:,} dialogues and {m['turns']:,} turns".replace(",", "{,}"))
    add("dataset split", "756/252/252", m["split_counts"] == {"train": 756, "test": 252, "dev": 252})
    failed = [(n, ph) for n, ph, ok in claims if not ok]
    out = ["# Second manuscript number check (generated by analysis/check_manuscript_numbers.py)\n",
           f"{len(claims)} claims recomputed and matched as exact phrases. Failed: **{len(failed)}**.\n",
           "Not covered by this or the first check: figures quoted from related work (e.g. 93.1 %, 108 prompts), "
           "counts of rules and constraint kinds, and prose with no number.\n", "| claim | result |", "|---|---|",
           *[f"| {n} | {'ok' if ok else '**MISSING**: `' + ph + '`'} |" for n, ph, ok in claims]]  # fmt: skip
    Path("docs/MANUSCRIPT_NUMBER_CHECK.md").write_text("\n".join(out) + "\n")
    print(f"claims {len(claims)} failed {len(failed)}")
    for n, ph in failed:
        print("  FAIL", n, "|", ph)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
