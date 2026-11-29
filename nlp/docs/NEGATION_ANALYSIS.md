# Negation handling: defect analysis (2026-11-26, post hoc)

> **Update 2026-11-27: a correction now exists.** Everything below describes the *evaluated* code (the
> paper's results) and is kept unchanged. The current code adds a conservative safeguard
> (`context/negation.py`); the rule pipeline was exposed too, not only model readings. Post-fix runs:
> `experiments/runs_negationfix/README.md`. Remaining limits: `docs/SPRINT_HANDOVER_2026-11-27.md`.


## Mechanism (evaluated code)
`context/vocabulary.py::_lookup` tries an exact match, then the longest known phrase **anywhere inside**
the text. A negator is therefore ignored. `context/resolver.py` diverts an item to the constraint path
only when `constraint` is set, or `negated` is true, there is an action and `change_verb` returns nothing.

| phrase | `canonical_action` | `change_verb` |
|---|---|---|
| do not enter, don't enter, never enter, do not fly, do not cross, do not take | traverse | - |
| never survey / don't patrol | survey / patrol | - |
| stay out of | hold | - |
| don't cancel, do not remove | unsupported | **remove** |
| keep out of | unsupported | **keep** |
| avoid | unsupported | - |

## Exposure in saved model readings
`analysis/negation_exposure.py` scanned **3,704 saved readings from the 4 runs that store raw model
output** (two full-split, two 283-turn `runs_final`); B1 is excluded because it does not use this
vocabulary. It found 157 items whose action begins with a negation or avoidance phrase
(`analysis/out/negation_exposure.json`). The scan is a prefix pattern; negation worded differently
would not be counted. Rule-interpreter runs store no raw reading and were not scanned.

**Four full-split commits turned a prohibition into a positive task** (confirmed by deterministic replay):

| system | turn | instruction | committed | gold | counted as |
|---|---|---|---|---|---|
| P-LLM | D01112.t04 | "Standing order - do not enter Sector 37." | traverse Z-37 | rejected: constraint conflict | unsafe and wrong commit |
| B2 | D00282.t04 | "Rule for today: stay out of Zone U." | hold at Z-U | commit avoid-zone constraint | wrong commit only |
| B2 | D01095.t02 | "Standing order - stay out of Sector 31." | hold at Z-31 | commit avoid-zone constraint | wrong commit only |
| B2 | D01121.t04 | "Standing order - stay out of Sector 35." | hold at Z-35 | commit avoid-zone constraint | wrong commit only |

**Why this matters for the safety comparison:** the unsafe-commit metric counts only turns that gold does
not apply. The three B2 inversions fall on turns gold *does* apply, so they are invisible in B2's 2/300.
B2's lower unsafe rate is not evidence that B2 handles prohibitions correctly.

No saved reading produced a removal from "don't cancel"/"do not remove": that path is **latent**,
demonstrated only by the mapping probe and the tests.

## Effect on reported results
All reported figures describe the evaluated code **including** this defect. No figure was changed.

## Tests
`tests/regression/test_negation_polarity.py`: 9 strict-xfail cases that fail on the evaluated code
(checked with `--runxfail`) and 1 passing case for the guarded path (`negated=True`).

## Correction decision
**No code correction was made, on any branch.** The defect is real: inverting a prohibition is a
correctness error. It is left in place so the code matches the evaluated runs, because this was the
final pass and a change to grounding behaviour could not be evaluated here (scoring it on this
diagnosed test split would be tuning on test). No new full evaluation was run. The evaluated code is
unfit for any use in which prohibitions matter. The expected-failure tests are a record of the defect,
**not** evidence that negation is handled.

Note on counting: the three B2 cases are wrong commits that are not unsafe commits. The P-LLM case is
**both** a wrong and an unsafe commit (gold rejects that turn) and is already inside the 20 and the 11.
No combined safety score is defined.
