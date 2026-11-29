"""Inter-annotator agreement on the independent set, and the disagreement list for adjudication.

    .venv/bin/python scripts/independent_agreement.py --out docs/INDEPENDENT_AGREEMENT.md

Reports PRE-ADJUDICATION agreement exactly as measured: per-field raw agreement plus Cohen's kappa
(exactly two annotators) or Fleiss' kappa (three or more), and normalised exact agreement on the free
text `target` field. Also writes `independent/adjudicated/to_adjudicate.csv` listing every turn where
annotators differ, with each annotator's label and rationale, for a third person to resolve.

Nothing here invents or imputes a label: turns an annotator left blank are counted as missing and
excluded from that field's agreement, and the count of exclusions is reported.
"""

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
ANN = ROOT / "independent" / "annotation"
ADJ = ROOT / "independent" / "adjudicated"
SCHEMA = json.loads((ROOT / "independent" / "schema.json").read_text())
CATEGORICAL = SCHEMA["categorical_fields_for_agreement"]
TEXT_FIELDS = SCHEMA["normalised_text_fields_for_agreement"]


def norm(s: str) -> str:
    return " ".join(s.strip().lower().split())


def cohen_kappa(pairs: list[tuple[str, str]]) -> float | None:
    """Two raters, categorical labels. None when undefined (no items, or no label variation)."""
    n = len(pairs)
    if n == 0:
        return None
    cats = sorted({c for p in pairs for c in p})
    po = sum(a == b for a, b in pairs) / n
    c1 = Counter(a for a, _ in pairs)
    c2 = Counter(b for _, b in pairs)
    pe = sum((c1[c] / n) * (c2[c] / n) for c in cats)
    if abs(1 - pe) < 1e-12:
        return None  # both raters used a single identical category: kappa undefined
    return (po - pe) / (1 - pe)


def fleiss_kappa(items: list[list[str]]) -> float | None:
    """Three or more raters; `items` is one list of labels per item (equal length assumed)."""
    items = [i for i in items if i]
    if not items:
        return None
    n = len(items[0])
    if n < 2 or any(len(i) != n for i in items):
        return None
    cats = sorted({c for i in items for c in i})
    big_n = len(items)
    p_j = {c: sum(i.count(c) for i in items) / (big_n * n) for c in cats}
    p_i = [(sum(i.count(c) ** 2 for c in cats) - n) / (n * (n - 1)) for i in items]
    p_bar = sum(p_i) / big_n
    pe = sum(v * v for v in p_j.values())
    if abs(1 - pe) < 1e-12:
        return None
    return (p_bar - pe) / (1 - pe)


def interpret(k: float | None) -> str:
    if k is None:
        return "undefined"
    for lo, label in ((0.8, "almost perfect"), (0.6, "substantial"), (0.4, "moderate"),
                      (0.2, "fair"), (0.0, "slight")):  # fmt: skip
        if k >= lo:
            return label
    return "poor (worse than chance)"


def load() -> dict[str, dict[tuple[str, str], dict[str, str]]]:
    out: dict[str, dict[tuple[str, str], dict[str, str]]] = {}
    for f in sorted(ANN.glob("*.csv")):
        with f.open(newline="") as fh:
            rows = list(csv.DictReader(fh))
        out[f.stem] = {(r["dialogue_id"], str(r["turn_id"])): r for r in rows}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    sheets = load()
    if len(sheets) < 2:
        print(f"Need at least two annotation sheets in {ANN}; found {len(sheets)}. "
              "This is expected until annotation has been carried out.", file=sys.stderr)  # fmt: skip
        return 1

    names = sorted(sheets)
    keys = sorted(set.intersection(*(set(s) for s in sheets.values())))
    results: dict[str, Any] = {}
    disagreements: list[dict[str, str]] = []

    for field in CATEGORICAL + TEXT_FIELDS:
        labelled = [k for k in keys if all(norm(sheets[n][k].get(field, "")) for n in names)]
        missing = len(keys) - len(labelled)
        if field in TEXT_FIELDS:
            vals = [[norm(sheets[n][k][field]) for n in names] for k in labelled]
        else:
            vals = [[sheets[n][k][field].strip().upper() for n in names] for k in labelled]
        raw = sum(len(set(v)) == 1 for v in vals) / len(vals) if vals else None
        kappa = cohen_kappa([(v[0], v[1]) for v in vals]) if len(names) == 2 else fleiss_kappa(vals)
        results[field] = {"items": len(labelled), "missing": missing, "raw_agreement": raw,
                          "kappa": kappa, "kappa_kind": "Cohen" if len(names) == 2 else "Fleiss",
                          "interpretation": interpret(kappa)}  # fmt: skip

    for k in keys:
        differing = {f for f in CATEGORICAL + TEXT_FIELDS
                     if len({(norm(sheets[n][k].get(f, "")) if f in TEXT_FIELDS
                              else sheets[n][k].get(f, "").strip().upper()) for n in names}) > 1}  # fmt: skip
        if differing:
            row = {"dialogue_id": k[0], "turn_id": k[1],
                   "utterance": sheets[names[0]][k]["utterance"],
                   "fields_in_dispute": ";".join(sorted(differing))}  # fmt: skip
            for n in names:
                for f in CATEGORICAL + TEXT_FIELDS:
                    row[f"{n}_{f}"] = sheets[n][k].get(f, "")
                row[f"{n}_rationale"] = sheets[n][k].get("rationale", "")
            disagreements.append(row)

    ADJ.mkdir(parents=True, exist_ok=True)
    if disagreements:
        with (ADJ / "to_adjudicate.csv").open("w", newline="") as fh:
            extra = ["final_label_per_field", "adjudicator_id", "adjudication_reason"]
            w = csv.DictWriter(fh, fieldnames=[*disagreements[0], *extra])
            w.writeheader()
            for r in disagreements:
                w.writerow(r)

    out = [
        "# Inter-annotator agreement, AERIS-Independent (pre-adjudication)\n",
        f"Annotators: {', '.join(names)} · turns labelled by all of them: **{len(keys)}**.  ",
        "These are PRE-adjudication numbers, reported exactly as measured. Adjudicated results are "
        "reported separately and never replace these.\n",
        "| field | items scored | missing (excluded) | raw agreement | kappa | kind | strength |",
        "|---|---|---|---|---|---|---|",
    ]
    for f, r in results.items():
        raw = f"{r['raw_agreement']:.3f}" if r["raw_agreement"] is not None else "—"
        kap = f"{r['kappa']:.3f}" if r["kappa"] is not None else "undefined"
        out.append(
            f"| `{f}` | {r['items']} | {r['missing']} | {raw} | {kap} | {r['kappa_kind']} | {r['interpretation']} |"
        )
    out += [
        f"\nTurns with at least one disagreement: **{len(disagreements)}** of {len(keys)} "
        f"({len(disagreements) / len(keys):.1%} if any).",
        "\nAdjudication queue written to `independent/adjudicated/to_adjudicate.csv`."
        if disagreements
        else "\nNo disagreements; no adjudication queue written.",
        "\nIf kappa on `expected_validation` is below 0.4 the protocol requires revising the "
        "guidelines and re-annotating with new annotators, not re-scoring this data.",
    ]
    a.out.write_text("\n".join(out) + "\n")
    a.out.with_suffix(".json").write_text(json.dumps(
        {"annotators": names, "turns": len(keys), "fields": results,
         "disagreement_turns": len(disagreements)}, indent=2))  # fmt: skip
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
