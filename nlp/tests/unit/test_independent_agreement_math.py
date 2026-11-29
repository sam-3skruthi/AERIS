"""Statistics used by the independent-set agreement report.

These fixtures are synthetic RATER LABELS used to verify the kappa implementations against
hand-computed values. They are not human annotations and are never reported as results.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from independent_agreement import cohen_kappa, fleiss_kappa, interpret, norm
from run_eval_independent import tokens, wilson


def test_cohen_kappa_matches_hand_computed_value() -> None:
    # 20 both-yes, 15 both-no, 5 A-only-yes, 10 B-only-yes  ->  po=0.70, pe=0.50, kappa=0.40
    pairs = [("Y", "Y")] * 20 + [("N", "N")] * 15 + [("Y", "N")] * 5 + [("N", "Y")] * 10
    k = cohen_kappa(pairs)
    assert k is not None and k == pytest.approx(0.4, abs=1e-9)


def test_cohen_kappa_perfect_and_chance() -> None:
    assert cohen_kappa([("A", "A"), ("B", "B")]) == pytest.approx(1.0)
    # one rater always A, the other always B: po=0, pe=0 -> kappa = 0 - 0 / 1 = 0.0
    assert cohen_kappa([("A", "B")] * 10) == pytest.approx(0.0)


def test_cohen_kappa_undefined_when_everyone_says_the_same_thing() -> None:
    assert cohen_kappa([("A", "A")] * 10) is None  # pe == 1, kappa undefined (not 1.0)
    assert cohen_kappa([]) is None


def test_fleiss_kappa_perfect_agreement() -> None:
    assert fleiss_kappa([["A", "A", "A"], ["B", "B", "B"]]) == pytest.approx(1.0)


def test_fleiss_kappa_hand_computed_negative_case() -> None:
    # 2 items, 3 raters: p_bar = 1/3, pe = 1/2 -> kappa = -1/3
    assert fleiss_kappa([["A", "A", "B"], ["A", "B", "B"]]) == pytest.approx(-1 / 3, abs=1e-9)


def test_fleiss_kappa_rejects_ragged_or_single_rater() -> None:
    assert fleiss_kappa([["A", "A"], ["B"]]) is None
    assert fleiss_kappa([["A"], ["B"]]) is None
    assert fleiss_kappa([]) is None


@pytest.mark.parametrize(
    ("k", "word"),
    [(0.9, "almost perfect"), (0.7, "substantial"), (0.5, "moderate"), (0.3, "fair"),
     (0.1, "slight"), (-0.2, "poor (worse than chance)"), (None, "undefined")],
)  # fmt: skip
def test_strength_labels(k: float | None, word: str) -> None:
    assert interpret(k) == word


def test_normalisation_of_free_text_targets() -> None:
    assert norm("  The  Zone A Survey ") == "the zone a survey"


def test_target_token_heuristic_ignores_stopwords() -> None:
    assert tokens("the survey of Zone A") == {"survey", "zone"}
    assert tokens("that task") == set()  # purely anaphoric: nothing to match on


def test_wilson_interval_brackets_the_point_estimate() -> None:
    lo, hi = wilson(2, 48)
    assert lo < 2 / 48 < hi and lo > 0 and hi < 1
    assert (round(lo, 4), round(hi, 4)) == (0.0115, 0.1398)  # value quoted in the manuscript
