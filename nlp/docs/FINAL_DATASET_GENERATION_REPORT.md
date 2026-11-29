# Final Dataset Generation Report — Milestone 1

**Status:** `GENERATED_AND_AUTOMATED_VALIDATION_PASSED`  
**Dataset Version:** `mission-dialogue/v2`  
**Generator Version:** `dataset-generator/0.7 (missionstate 0.0.1)`  
**Master Seed:** `20260922`  
**Target Output Directory:** `data/processed/final_v1/`  
**Timestamp:** 2026-11-11T14:16:38Z (UTC) / 2026-11-11 19:46:38 (Local)  

---

## 1. Generation Parameters & Specifications

- **Generator Version:** `0.7` (`generator.py`, DEC-051 / DEC-052)
- **Master Seed:** `20260922`
- **Total Dialogues:** 1,260
- **Total Turns:** 7,856
- **Allocation Schedule:** `weighted` (`scaling.SCALING_WEIGHTS`, 42 schedule slots per round across 30 rounds)
- **Split Distribution:**
  - **Train:** 756 dialogues (60.0%) / 4,717 turns
  - **Dev:** 252 dialogues (20.0%) / 1,570 turns
  - **Test:** 252 dialogues (20.0%) / 1,569 turns
- **Template Registry Hash:** `0b76cf635aa84af9`
- **Lexicon Hash:** `07ea4a624ef2bffb`

---

## 2. Exact Executed Commands & Exit Codes

### Precondition Checks
- Pre-generation allocation dry-run validation:
  ```bash
  cd /Users/aeris-user/Developer/drone/nlp
  uv run python scripts/dry_run_allocation.py --seed 20260922 --dialogues 1260 --schedule weighted --enumerate --out /tmp/allocation_check.md
  ```
  *Exit Code:* 0 (All 56 pools PASS, 0 FAIL, 0 WARN)

### Generation
- Final dataset generation command:
  ```bash
  cd /Users/aeris-user/Developer/drone/nlp
  uv run python scripts/generate_dataset.py \
    --seed 20260922 \
    --dialogues 1260 \
    --schedule weighted \
    --out data/processed/final_v1
  ```
  *Exit Code:* 0  
  *Terminal Output:*
  ```text
  duplicate pressure: 44 re-seeds over 1260 dialogues (rate 0.035); attempts used: {0: 1229, 1: 22, 2: 6, 3: 2, 4: 1}
  wrote 1260 dialogues / 7856 turns to data/processed/final_v1 (seed 20260922)
  ```

### Automated Validation
- Dataset replay and validation command:
  ```bash
  cd /Users/aeris-user/Developer/drone/nlp
  uv run python scripts/validate_dataset.py \
    --data data/processed/final_v1 \
    --report docs/DATASET_FINAL_VALIDATION.md
  ```
  *Exit Code:* 0  
  *Report Written To:* `nlp/docs/DATASET_FINAL_VALIDATION.md`

### Human-Audit Sheet Generation
- Stratified audit sheet generation command:
  ```bash
  cd /Users/aeris-user/Developer/drone/nlp
  uv run python scripts/human_audit_sheet.py \
    --data data/processed/final_v1 \
    --out data/processed/final_v1/human_audit_sheet.md
  ```
  *Exit Code:* 0  
  *Terminal Output:* `wrote data/processed/final_v1/human_audit_sheet.md: 960 items, 96 repeats`

---

## 3. Automated Validation Results & Invariants

Validation was executed against all 1,260 dialogues (7,856 turns) and verified with **0 hard-check issues**:

| Check Category | Result | Invariant / Requirement |
|---|---|---|
| **Hard Issues** | **0** | Zero schema, state-consistency, or constraint errors |
| **Gold Execution Replay** | **7,856 / 7,856 (100%)** | All stored states, diffs, and verdicts reproduced exactly via gold requests |
| **Resolver Agreement** | **7,856 / 7,856 (100%)** | `ContextResolver` reproduces step gold requests and states across all turns |
| **Realization Leakage** | **0** | Zero held-out test realization shapes appeared in training data |
| **OOD Surface Grounding** | **622 / 622 (100%)** | All `ood_lexical` test turns contain verified held-out lexical items |
| **Pattern Novelty** | **729 turns** | All `ood_pattern` turns match held-out template pool |
| **First-Turn Duplicates** | **0** | Evaluated via `FirstTurnAllocator` mixed-radix candidate exploration |
| **Entity-Name Overlap** | **None** | Disjoint entity pools across train/dev/test splits |
| **Rule Baseline Diagnostic (B0)** | **2,542 / 7,856 (32.4%)** | Baseline rule parser rate (diagnostic, not a dataset error) |
| **Reproducibility** | **1,260 / 1,260 (100%)** | Complete dataset verified regenerable from master seed |

---

## 4. Conflict & Scenario Family Coverage

### A. Conflict Types (All 8 Contract Classes Represented Across All Splits)
| Conflict Type | Dev (252 dia) | Test (252 dia) | Train (756 dia) | Total |
|---|---|---|---|---|
| `constraint_conflict` | 60 | 60 | 180 | 300 |
| `dependency_conflict` | 24 | 24 | 72 | 120 |
| `priority_conflict` | 12 | 12 | 36 | 60 |
| `reference_conflict` | 60 | 60 | 180 | 300 |
| `resource_conflict` | 12 | 12 | 36 | 60 |
| `spatial_conflict` | 12 | 12 | 36 | 60 |
| `task_conflict` | 24 | 24 | 72 | 120 |
| `temporal_conflict` | 36 | 36 | 108 | 180 |
| **Total Conflict Instances** | **240** | **240** | **720** | **1,200** |

### B. Scenario Families (16 Families, Weighted Schedule 1:1:3)
- `ambiguity_clarification`: 30 dev, 30 test, 90 train (Total: 150)
- `basic_lifecycle`: 6 dev, 6 test, 18 train (Total: 30)
- `constraint_conflict_override`: 24 dev, 24 test, 72 train (Total: 120)
- `declaration_and_alias`: 6 dev, 6 test, 18 train (Total: 30)
- `dependency`: 12 dev, 12 test, 36 train (Total: 60)
- `long_mixed`: 24 dev, 24 test, 72 train (Total: 120)
- `priority_strict`: 12 dev, 12 test, 36 train (Total: 60)
- `reprioritization`: 12 dev, 12 test, 36 train (Total: 60)
- `resource`: 12 dev, 12 test, 36 train (Total: 60)
- `spatial`: 12 dev, 12 test, 36 train (Total: 60)
- `spatial_contradiction`: 12 dev, 12 test, 36 train (Total: 60)
- `task_duplication`: 12 dev, 12 test, 36 train (Total: 60)
- `temporal`: 18 dev, 18 test, 54 train (Total: 90)
- `temporal_conflicts`: 18 dev, 18 test, 54 train (Total: 90)
- `track_deliver_rtb`: 12 dev, 12 test, 36 train (Total: 60)
- `unsupported_and_noop`: 30 dev, 30 test, 90 train (Total: 150)

### C. Test Split Hard Sets
Out of 1,569 test turns, 1,361 turns (86.7%) belong to at least one hard evaluation set:
- `hard_unseen_pattern`: 729
- `hard_unseen_lexical`: 622
- `hard_priority`: 294
- `hard_contradiction`: 180
- `hard_temporal`: 162
- `hard_compound`: 132
- `hard_long_context`: 120
- `hard_coreference_ambiguity`: 60
- `hard_clarification_continuation`: 60
- `hard_unsupported`: 60

---

## 5. Transition Outcomes & State Engine Fidelity

All 7,856 turns evaluated through the deterministic state engine:
- `VALID / COMMITTED`: 5,876 (74.8%)
- `INVALID_REQUEST / NOT_APPLIED`: 900 (11.5%)
- `VALID / NO_CHANGE`: 480 (6.1%)
- `NEEDS_CLARIFICATION / NOT_APPLIED`: 300 (3.8%)
- `UNSUPPORTED_REQUEST / NOT_APPLIED`: 300 (3.8%)

---

## 6. Pre- and Post-Generation Baseline Integrity

To guarantee that generator inputs, historical benchmarks, and rejected datasets were untouched, SHA-256 hashes were recorded prior to generation and verified post-generation:

| Dataset Artifact | Pre-Gen SHA-256 | Post-Gen SHA-256 | Match |
|---|---|---|:---:|
| `data/frozen/pilot_v7/dialogues.jsonl` | `f176fe13...9bb62` | `f176fe13...9bb62` | **VERIFIED** |
| `data/frozen/pilot_v7/manifest.json` | `9d4a9d0f...9dd67` | `9d4a9d0f...9dd67` | **VERIFIED** |
| `data/frozen/pilot_v7/allocation_trace.json` | `9d0a4f50...a11ba` | `9d0a4f50...a11ba` | **VERIFIED** |
| `data/processed/final_v1_candidate/dialogues.jsonl` | `97abfd72...8f01f` | `97abfd72...8f01f` | **VERIFIED** |
| `data/processed/final_v1_candidate/manifest.json` | `ba2c11ca...3f5c4` | `ba2c11ca...3f5c4` | **VERIFIED** |
| `data/processed/final_v1_candidate_gen06/dialogues.jsonl` | `b1aff763...c0961` | `b1aff763...c0961` | **VERIFIED** |
| `data/processed/final_v1_candidate_gen06/manifest.json` | `d9df9776...ca23fb` | `d9df9776...ca23fb` | **VERIFIED** |
| `data/processed/final_v1_candidate_gen06/allocation_trace.json` | `1407db10...cb83ae` | `1407db10...cb83ae` | **VERIFIED** |

---

## 7. Human-Audit Status & Review Protocol

- **Audit Sheet Location:** `data/processed/final_v1/human_audit_sheet.md`
- **Sample Metrics:**
  - Total audit items: 960 turns (20 turns per cell across 48 stratified cells)
  - Inter-annotator repeats: 96 items (10% repeat sample)
  - Cells evaluated: 16 scenario families × 3 dataset splits = 48 audit cells
- **Pending Review Status:**
  - The audit sheet has been generated deterministically using seed `20260922`.
  - **The human review has NOT been conducted yet.**
  - In accordance with project standards, the dataset is marked as `GENERATED_AND_AUTOMATED_VALIDATION_PASSED` and must not be marked `FULLY_RESEARCH_AUDITED` until human reviewers grade the sampled turns against naturalness, grammatical fluency, and domain realism.

---

## 8. Summary of Warnings, Limitations & Observations

1. **Duplicate Pressure:** 44 re-seeds were triggered during generation across later turns (rate 0.035, well within the `MAX_ATTEMPTS = 8` threshold; max attempt used was 4). First-turn allocation was 100% collision-free.
2. **Acceptable Semantic Overlap:** 456 test turns share underlying core pattern shapes with train (permitted under protocol rev. 3, as entity names and slot values are strictly held-out).
3. **No Code / Spec Drift:** No source files under `src/missionstate/dataset/` or specs were altered during this process.

