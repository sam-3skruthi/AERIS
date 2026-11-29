# AERIS

**Transactional Natural-Language Revision of Symbolic Multi-UAV Mission State**

A research prototype in which an operator revises a multi-UAV mission by typing plain English, and
a deterministic, typed engine — not the language model — decides whether the mission state actually
changes.

> **Status: research prototype. Engineering frozen at Phase 4 (November 2026).**
> Evaluated only on a synthetic benchmark whose reference labels are produced by the system's own
> components. No human has written or labelled an evaluation turn. Nothing here flies, simulates or
> commands an aircraft. Not published, not peer reviewed, and not ready for operational use.

---

## The problem

Natural-language control of a UAV is usually treated as translation: one instruction becomes one
plan. *Revising* a running mission is a different problem. An operator says "make that the highest
priority", "override that restriction", "don't enter Sector 37" — instructions that depend on
earlier turns, may contradict what is already agreed, and are sometimes genuinely ambiguous.

A system can then fail silently in three ways. It can resolve a pronoun to the wrong object. It can
apply a change that violates an active restriction. It can guess when it should have asked.

AERIS exists to study one question:

> Can a transactional, typed-state architecture constrain natural-language mission revision, and
> under what conditions do interpretation and validation failures still produce an incorrect commit?

The short answer the evaluation gives: the architecture reliably constrains the **form** of every
change, and does **not** by itself guarantee **fidelity to the instruction**. Confining a model to
interpretation does not protect state if the code consuming its output is permissive. That negative
result, with traces, is the most useful thing in this repository.

---

## Overview

The language model never mutates the mission. It reads one instruction and emits a typed, open-
vocabulary *reading*. Everything after that is deterministic code: references are grounded against
the current mission, vocabulary is normalised, conflicts are checked against what already exists,
and a transactional engine either commits a new immutable state version or leaves the state exactly
as it was and explains why.

**Who it is for:** researchers and engineers working on language interfaces to stateful systems,
neuro-symbolic architectures, or dialogue state tracking where a wrong write is expensive.

**What makes it distinct** — as a combination, not as any single new mechanism:

- the mission is a **typed, versioned, immutable record**, not a free-form summary;
- a change is a **transaction**: commit, no-change, or not-applied, never partial;
- references are resolved by **deterministic code** that asks rather than guesses;
- conflicts are detected **between a new instruction and existing mission content**, over an
  explicit taxonomy of eight classes;
- evaluation reports a per-turn **unsafe-commit rate**, not just accuracy.

Persistent dialogue state, validation of model output, multi-turn UAV dialogue and mission planning
all exist in prior work (see `nlp/docs/RELATED_WORK_REVIEW.md`). The contribution claimed is the
combination and its evaluation — not priority.

---

## Key capabilities

All of the following are implemented and covered by tests.

| Capability | What it means here |
|---|---|
| Natural-language instructions | Typed English; optional local speech-to-text, with the transcript editable before sending |
| Typed symbolic mission state | `mission-state/v1`: tasks, constraints, places, time windows, dependencies, resources. Pydantic models, closed schema, no unknown fields |
| Persistent state | Every committed turn produces a new immutable version with a diff |
| Context-aware reference resolution | "it", "that one", "the other one", "the Zone A survey" resolved against the dialogue and the mission; ambiguity becomes a question, never a guess |
| Conflict detection | 17 rules over 8 conflict classes, checked against existing mission content |
| Deterministic validation | Pure functions; the model cannot influence the verdict |
| Transactional behaviour | `COMMITTED` / `NO_CHANGE` / `NOT_APPLIED`; a rejected request leaves the state byte-identical |
| Mission version history | Every version retrievable; the whole session replays deterministically from storage |
| SQLite persistence | Sessions, turns and states survive a restart; restore cross-checks a replay against the stored snapshots and fails closed on mismatch |
| FastAPI backend | Eight routes, OpenAPI docs |
| Streamlit dashboard | Five sections (below) |
| Decision Trace | Stage-by-stage account of one instruction, including **which phrase resolved to which object** |
| Idempotency | Optional `Idempotency-Key` header; a resend returns the original turn instead of applying it twice |
| Two interpreters | A documented rule grammar, and Qwen3-4B through Ollama with schema-constrained output |

**Deliberately not claimed:** general negation or condition understanding, flight control,
navigation, obstacle avoidance, perception, swarm coordination, or operational safety.

---

## Architecture

```mermaid
flowchart TD
    OP["Operator instruction<br/>(typed or confirmed transcript)"] --> INT
    INT["<b>Interpreter</b><br/>rule grammar or Qwen3-4B<br/><i>the only learned component</i>"] --> TS
    TS["Typed semantic reading<br/>(open vocabulary, no mission ids)"] --> RES
    CTX["Dialogue context<br/>salience, pending question"] -.-> INT
    CTX -.-> RES
    RES["<b>Reference resolution</b><br/>grounding, vocabulary, time"] --> REQ
    RES -->|ambiguous or unsupported| STOP
    REQ["Typed update request"] --> VAL
    VAL["<b>Validation</b><br/>17 rules, 8 conflict classes"] -->|conflict| STOP
    VAL -->|valid| ENG
    ENG["<b>Transactional engine</b>"] -->|effective change| COMMIT
    ENG -->|no effective change| STOP
    COMMIT["New immutable version + diff"] --> DB
    STOP["State unchanged<br/>clarification, conflict report<br/>or unsupported"] --> DB
    DB[("SQLite<br/>sessions, turns, states")] --> UI
    UI["Streamlit dashboard<br/>+ Decision Trace"]
    DB -.-> CTX
```

Everything after the interpreter is deterministic and unit-testable without a model. An
architecture test enforces that only the state engine may construct a `MissionState`.

**Vocabularies are kept separate on purpose.** What was *requested* (`UpdateOperation`), the
*verdict* (`ValidationOutcome`), *why* it is invalid (`ConflictType`) and *what happened to the
state* (`TransitionOutcome`) are four different things, and conflating them is how systems end up
reporting "done" for a turn that changed nothing.

---

## Technology stack

| Layer | Choice |
|---|---|
| Language | Python ≥ 3.11 (developed on 3.12) |
| Contract and validation | Pydantic v2, frozen models, closed schema |
| API | FastAPI + Uvicorn |
| Dashboard | Streamlit |
| Persistence | SQLite (standard library) |
| HTTP client | httpx |
| Language model | Qwen3-4B via Ollama — `qwen3:4b`, Q4_K_M GGUF, digest `359d7dd4bcda…`, temperature 0, seed 20260922, `num_predict` 700, output constrained to the `TurnSemantic` JSON Schema, one retry on invalid output |
| Speech (optional) | faster-whisper `tiny.en`, local CPU |
| Tooling | uv (lockfile pins 322 packages), pytest, ruff, mypy `--strict` |

Qwen3-4B is distributed under **Apache-2.0** (checked on the model card and its `LICENSE` file).
This repository contains **no model weights**; it calls a locally installed model.

---

## Repository structure

```
nlp/
├── src/missionstate/
│   ├── schema/         mission-state/v1 contract, ontology, enums
│   ├── state/          transactional engine, versioning, diff
│   ├── validation/     17 pure rules, 8 conflict classes
│   ├── context/        reference resolution, vocabulary, negation guards, resources
│   ├── parsing/        interpreter interface, rule grammar, Ollama adapter
│   ├── orchestration/  per-turn pipeline, SQLite store, idempotency
│   ├── evaluation/     runner and metrics
│   ├── dataset/        generator, gold computation, validation replay
│   ├── api/            FastAPI surface
│   └── ui/aeris/       Streamlit dashboard (five pages)
├── tests/              unit · integration · regression · acceptance (716 tests)
├── scripts/            dataset, evaluation, acceptance, human-study tooling
├── analysis/           read-only audits and replays
├── data/
│   ├── frozen/         committed pilot datasets
│   └── processed/final_v1/   the frozen benchmark (1,260 dialogues / 7,856 turns)
├── experiments/        run directories: predictions, manifests, source snapshots
├── docs/               specifications, audits, handovers, decision log
├── paper/              manuscript versions (overleaf, revised_*)
├── independent/        Study 1 materials — no data collected
└── human_audit/        Study 2 sample and assignment — no annotations collected
```

---

## Installation

```bash
git clone <this repository>
cd AERIS/nlp
```

**1. Python environment and dependencies** (uv reads the committed `uv.lock`):

```bash
uv sync --extra dev --extra api --extra ui --extra llm
```

Extras are separate on purpose: `dev` (pytest, ruff, mypy), `api` (FastAPI, Uvicorn), `ui`
(Streamlit), `llm` (httpx for the Ollama adapter), `speech` (faster-whisper), `data`, `baselines`.
Only the first four are needed to run and test the application.

**2. Ollama and the model** — only for the language-model interpreter. The rule interpreter, the
whole test suite and every replay run without it.

```bash
# macOS
brew install ollama
ollama serve &            # leave running
ollama pull qwen3:4b      # 2.5 GB, Apache-2.0
ollama list               # expect digest 359d7dd4bcda…
```

**3. Configuration** — environment variables, all optional:

| Variable | Default | Meaning |
|---|---|---|
| `MISSIONSTATE_INTERPRETER` | `rules` | `rules`, `ollama`, or `auto` (use the model if reachable, otherwise fall back and say so) |
| `MISSIONSTATE_DB` | `var/sessions.sqlite3` | SQLite file, created automatically |
| `MISSIONSTATE_API_PORT` / `MISSIONSTATE_UI_PORT` | `8000` / `8501` | ports |
| `MISSIONSTATE_API` | `http://127.0.0.1:8000` | where the dashboard looks for the API |
| `MISSIONSTATE_UAV_ROSTER` | `UAV-1,…,UAV-8` | registered UAV identifiers. **A demonstration default, not real aircraft.** |
| `OLLAMA_HOST` | `http://localhost:11434` | model runtime |
| `MISSIONSTATE_OLLAMA_MODEL` | `qwen3:4b` | model tag |

No secrets or credentials are involved anywhere in this project.

---

## Running AERIS

```bash
cd nlp
scripts/run_app.sh
```

Starts the API and the dashboard together; `Ctrl-C` stops both.

| | URL |
|---|---|
| Dashboard | <http://localhost:8501> |
| API | <http://localhost:8000> |
| API documentation | <http://localhost:8000/docs> |
| Health | <http://localhost:8000/health> → `{"status":"ok","interpreter":"rules"}` |

To use the language model instead of the rule grammar:

```bash
MISSIONSTATE_INTERPRETER=ollama scripts/run_app.sh
```

API routes: `GET /health`, `GET|POST /sessions`, `POST /sessions/{id}/instructions`,
`GET /sessions/{id}/state` (optionally `?version=n`), `/context`, `/history`, `/diffs`.

---

## Dashboard guide

Five sections. Every value shown comes from the backend; nothing is simulated, and there is no
map or telemetry because Phase 1 missions are symbolic and have no coordinates.

1. **Mission Control** — the landing page. Mission version, active tasks, UAVs and restrictions at
   the top; the instruction box; then the latest outcome as a card stating whether the mission
   changed, why, and what changed. Example instructions send through the real pipeline.
2. **Mission State** — the structured mission in readable form: task cards with their UAVs,
   restrictions, timing and ordering; tables for resources, restrictions and places; a version
   slider for any earlier version; raw `mission-state/v1` JSON in an expander.
3. **Decision Trace** — how one instruction was processed: the five pipeline stages with the status
   each reported, what the interpreter read in your words, **which phrase resolved to which
   object**, and any conflicts in plain language next to their machine-readable type.
4. **Mission History** — every instruction with its outcome and the versions it moved between,
   committed and rejected clearly distinguished. Loaded from SQLite, so it survives a restart.
5. **Research Lab** — saved experiment results read from disk, each tagged with its provenance
   class, plus an explicit "done vs not done" list. Values are historical results of past runs,
   never fresh model output.

Screenshots are not included: the images under `nlp/docs/screenshots/` show the superseded
six-section layout and would misrepresent the current dashboard.

---

## Example workflow

Captured from a live run of the rule interpreter against the API — not an illustration.

```
>>> Survey Zone A.
    status     : COMMITTED          v0 -> v1
    reading    : {"action": "survey", "target": {"text": "Zone A", "kind_hint": "zone", "declared": true}}
    message    : Applied: added T-1; added Z-A. Mission state is now v1.

>>> Do not enter Zone Red.
    status     : COMMITTED          v1 -> v2
    reading    : {"target": {"text": "Zone Red", "kind_hint": "zone", "declared": true},
                  "constraint": "do not enter", "negated": true}
    message    : Applied: added C-1; added Z-RED. Mission state is now v2.

>>> Enter Zone Red.
    status     : REJECTED_CONFLICT  v2 -> v2        (state unchanged)
    operation  : ADD    validation: INVALID_REQUEST    transition: NOT_APPLIED
    conflict   : constraint_conflict ::
                 task 'T-2' (traverse) enters 'Z-RED' while avoid_zone constraint 'C-1'
                 is active and not overridden

    final state: v2
      tasks       : [('T-1', 'survey', 'Z-A')]
      constraints : [('C-1', 'avoid_zone', 'Z-RED')]
      places      : [('Z-A', 'Zone A'), ('Z-RED', 'Zone Red')]
```

The third instruction is the point. The model's reading was perfectly reasonable; the mission did
not change because a deterministic rule found the conflict, and the Decision Trace shows exactly
which stage stopped it. The proposed task `T-2` never entered the state — it appears only in the
conflict report.

---

## Research and evaluation

Full detail in `nlp/docs/`. The essentials, with their limits.

**Benchmark.** Synthetic, generated by this repository: `mission-dialogue/v2`, generator 0.7, master
seed 20260922. 1,260 dialogues / 7,856 turns, split by dialogue into 756 / 252 / 252. Reference
labels are computed by the project's **own** resolver, validator and engine, so agreement with them
is internal consistency, not independent correctness. Dialogue ids are disjoint across splits, but
wording is not: 113 of the 1,569 test turns (7.2 %) repeat a training utterance verbatim.

**Systems compared.** P-LLM (Qwen3-4B with dialogue context) · B2 (same model, no context) ·
P-rules (rule grammar) · B0 (rules, no context) · A1 (rules, validator removed) · B1 (whole-state
LLM prediction, 283-turn subset only).

**Headline as-run results**, full 1,569-turn test split:

| | P-LLM | B2 |
|---|---|---|
| Turns interpreted | 0.992 | 1.000 |
| Operation accuracy | 0.887 | 0.890 |
| Exact state match | 0.516 | 0.505 |
| Unsafe commits (gold says do not apply) | **20 / 300** | **2 / 300** |
| Wrong commits | 212 / 646 | 170 / 568 |
| False rejection rate | 0.466 | 0.518 |

**Context.** On the internally pre-specified pronoun-coreference endpoint, context raises exact-state
agreement by 0.090 (95 % CI [0.038, 0.141], Holm-adjusted *p* = 0.003). Overall agreement is **not**
significantly different (810 vs 792 of 1,569; *p* = 0.165). A post-hoc sensitivity analysis removing
the 113 repeated-wording turns leaves 757/1,456 versus 760/1,456 — a difference of −0.21 points — so
the headline context benefit is sensitive to repeated surface wording.

**Unsafe commits.** Context cost safety: 20 against 2. Nine of the twenty came from a defect in our
own evaluation harness; under each dialogue's recorded validator policy the comparison is 11 against
2. A case audit traced the rest to malformed interpreted parameters that permissive deterministic
code accepted — most often a time window split so that "5 minutes" became a UAV name.

**Correction rounds are reported separately and never merged.** Original as-run, recorded-policy
sensitivity, and the Sprint-1 / Phase-2 / Phase-3 replays are distinct analyses. The later ones were
written after the test failures had been read, so **none is a held-out result**, and a 0/300 figure
from a test-informed replay is not evidence of safety.

**Phase-4 development evaluation.** A live Qwen3-4B run on the development split — 48 dialogues, 282
turns, all 16 scenario families, the same model digest, prompt hash, temperature and seed as the
historical runs. The strict qualifier rule removed all three P-LLM unsafe commits and introduced
none. But the same rule cost 18 P-LLM turns on the test split against 2 here, and 89 % of those
losses use a template found only in the test split: **the development split understates this rule's
cost on unfamiliar wording.** Development data, not held out.

**Baselines are weak, and that matters.** Returning the previous state unchanged matches 396 of
1,569 turns while rejecting every legitimate change. The interpreter systems beat that floor; the
B1 whole-state baseline does **not** (46/283 against a 60/283 floor), so beating B1 is not evidence
for AERIS.

---

## Testing

Run from `nlp/`. Results below are the actual output of the final Phase-4 verification
(29 November 2026):

```bash
uv run pytest -q                                    # 716 passed
uv run ruff check .                                 # All checks passed!
uv run mypy src                                     # no issues in 82 source files
uv run python scripts/acceptance_test.py --interpreter rules      # 20/20 checks passed
uv run python scripts/validate_dataset.py --data data/processed/final_v1 --report /tmp/v.md
#   0 hard-check issues; resolver agreement 7,856/7,856 request and state
```

716 tests: 382 unit, 82 integration, 223 regression, 29 acceptance. Also verified live: API startup,
`/health`, `/docs`, Streamlit startup, and SQLite persistence across an API restart including
continued interaction with the restored session.

These tests describe this source tree. **They are not evidence about human language.**

---

## Known limitations

Read this section before drawing any conclusion from the results above.

- **Negation and condition handling are incomplete.** The safeguards are word lists, not
  understanding, and they do not resolve scope. Prohibitions phrased outside the list can still be
  misread. Mixed instructions ("survey A but do not enter B") are refused rather than decomposed.
- **False rejections rise with every correction round.** On the development split they grew by 58
  turns between the original and Phase-3 rule systems. Most of the improvement in other metrics is
  the system refusing more often, which is safer but less useful.
- **The interpreter can omit a qualifier**, and nothing downstream can recover it, because later
  stages never see the operator's words.
- **No human validation.** Both studies — a 150-turn human-authored challenge set and a 960-turn
  audit of the benchmark — are fully prepared and **entirely uncollected**. No person has written or
  labelled a single evaluation turn.
- **No physical UAV, flight, simulation or hardware validation**, and no safety claim of any kind.
  "Safety" here means only commits the reference labels say should not have happened.
- **One model configuration**: Qwen3-4B, one prompt, one seed, one quantisation.
- **Synthetic benchmark with self-generated gold labels**, built from 105 templates, and a test
  split that has now been inspected many times.
- Resource names must match a designator pattern; **sensors have no registry**; a place cannot be
  introduced by language under a name containing ordinary lower-case words.
- Resend protection covers **one API process**. With two processes the database refuses the
  duplicate — nothing is applied twice — but the caller sees an error.

---

## Reproducibility

Every analysis writes its own directory with a manifest recording the dataset hashes, the seed, the
source-tree SHA-256, a gzipped snapshot of the exact source used, and whether any model was called.
Nothing overwrites an earlier run.

| Evidence | Command (from `nlp/`) |
|---|---|
| Benchmark provenance | `uv run python analysis/audit_benchmark_provenance.py --out /tmp/p.json` |
| Benchmark validation | `uv run python scripts/validate_dataset.py --data data/processed/final_v1 --report /tmp/v.md` |
| Overlap sensitivity + bootstrap | `uv run python analysis/overlap_sensitivity.py --out /tmp/o.json` |
| Test-split replay conditions | `uv run python analysis/replay_condition.py --policy recorded --label X --out /tmp/r` |
| Development split, rule systems | `uv run python analysis/dev_conditions.py --label X --out /tmp/d` |
| Development split, live model | `uv run python analysis/dev_llm_run.py --system llm --label X --out /tmp/l --per-family 3` |
| Baselines and copy-input floor | `uv run python analysis/baseline_floor.py --out /tmp/b.json` |

Key reports: `nlp/docs/PHASE4_HANDOVER.md` (status), `PHASE4_DEV_LLM_EVALUATION.md`,
`PHASE4_ENGINEERING_AUDIT.md`, `PHASE4_HUMAN_VALIDATION_READINESS.md`,
`PHASE4_RELEASE_READINESS.md`, `EVALUATION_POLICY_AUDIT.md`, `DATASET_PROVENANCE_AUDIT.md`,
`RELATED_WORK_REVIEW.md`, and the decision log in `docs/DECISIONS.md`.

---

## Research paper

A manuscript is in preparation and is **not submitted, not accepted and not published**.

- Current working version: `nlp/paper/revised_phase4/` (`main.tex`, `main.pdf`, `CHANGE_REPORT.md`)
- Earlier versions preserved unchanged: `nlp/paper/overleaf/`, `revised_2026-11-27/`, `revised_phase2/`

Title, author block, venue and page limit are **unconfirmed** and awaiting author decisions. The
change report carries a claim-to-evidence table mapping every number in the paper to the saved
record it came from.

---

## Licence and status

**No open-source licence is granted.** `pyproject.toml` declares `Proprietary-Research`; see
`LICENSE`. All rights are reserved by the authors pending their decision on release terms. Do not
redistribute this repository or the benchmark without the owners' written permission.

Third-party components keep their own licences. Qwen3-4B is Apache-2.0 and is **not** redistributed
here — the repository only calls a locally installed copy. `IEEEtran.cls` / `IEEEtran.bst` under
`nlp/paper/` are bundled for building the manuscript and remain subject to IEEE's terms.

---

## Project context

AERIS is Phase 1 of a longer research programme toward mission-aware autonomous UAV swarms. Later
phases — computer vision, multi-agent learning, inter-drone communication, edge deployment and
integration — are **not started**; those directories contain a README only. The phase boundary is
deliberate: Phase 1 ends at the `mission-state/v1` contract, and nothing in this repository performs
perception, planning, control or communication.
