# Final handover checklist (audit of 2026-11-23)

Legend: ✅ verified by me today · 🟡 verified earlier in the sprint / partially · ❌ defect or not done · ❔ unverified.
Evidence is cited so the next person can repeat it.

## A. Install and run (documented in `README.md`)
| # | Item | Status | Evidence / note |
|---|---|---|---|
| 1 | `uv venv && uv pip install -e ".[dev,api,ui,llm,speech]"` in a *fresh* venv | 🟡 | Sprint log: fresh venv, install OK, `pytest` 426 passed (same machine, warm uv cache). Not repeated today. |
| 2 | Same on another machine / OS / Python 3.11 | ❔ | Only macOS arm64 + Python 3.12 tested; `requires-python >=3.11` untested. |
| 3 | `uv.lock` consistent with `pyproject.toml` | ❌ | `uv lock --check` fails ("needs to be updated"); new extras (api/ui/llm/speech pins incl. `av<17`) are not locked. README uses `uv pip install -e`, which works, but `uv sync` would rewrite the lock. Fix: run `uv lock` (owner decision). |
| 4 | `scripts/run_app.sh` starts API + Streamlit | ✅ | Run today with temp DB: `/health` → `{"status":"ok","interpreter":"rules"}`, Streamlit `/_stcore/health` 200, `POST /sessions` OK; processes stopped afterwards (none left). |
| 5 | Default DB location | ✅/note | `var/sessions.sqlite3` relative to `nlp/` (script `cd`s there). Not created by my check (temp DB used). Back up this file to keep sessions. |
| 6 | `.env.example` | ❌ | Says "copy to .env", but no code or script loads `.env`; values must be exported. Misleading; fix text or add loading. |
| 7 | Ollama + `qwen3:4b` instructions | 🟡 | Model pulled and used (digest 359d7dd4bcda…); README steps match. Other machines/hardware untested; `qwen3.5:9b` rejects JSON-schema output on this Ollama build (documented). |
| 8 | Whisper first use | 🟡 | Needs internet for model download (`tiny.en`); `av` must stay `<17` (documented in pyproject/troubleshooting). |
| 9 | Hardware requirements stated | 🟡 | README gives the tested machine (Apple Silicon, 24 GB) and ~3 GB for the model; no minimum-spec test. |
| 10 | Troubleshooting guide | ✅ | `docs/TROUBLESHOOTING.md` present; entries correspond to errors actually encountered. |

## B. Verification commands
| # | Command | Result today |
|---|---|---|
| 11 | `pytest -q` (persistence + API + orchestrator subset re-run) | ✅ 26 passed; full suite 426 passed (last full run before this audit; unchanged code since) |
| 12 | `ruff check .` | ❌ 1 error — `ui/components.py` (not part of verified app) |
| 13 | `mypy src` (strict) | ❌ 14 errors in 5 UI files (see FINAL_RESEARCH_AUDIT §6); 0 elsewhere. A newcomer following README step 5 will see failures. |
| 14 | `scripts/acceptance_test.py --interpreter rules` | ✅ saved log re-counted: 21 PASS / 0 FAIL |
| 15 | `scripts/acceptance_test.py --interpreter ollama` | 🟡 saved log re-counted: 14 PASS / 7 FAIL (not a pass; single non-deterministic sample) |
| 16 | `scripts/validate_dataset.py --data data/processed/final_v1` | ✅ (sprint) 0 hard issues, resolver agreement 7856/7856; dataset mtimes unchanged (11 Nov) |

## C. Functional areas
| Area | Status | Basis |
|---|---|---|
| Interpreter → resolver → validator → engine pipeline | ✅ | tests + acceptance (rules) |
| Persistence across restart (state, history, context, pending clarification) | ✅ | `tests/integration/test_persistence.py` (5 tests incl. tamper detection) + acceptance #11 (API process actually restarted) |
| Restore uses replay (no LLM call) | ✅ (code/tests) | `orchestration/service.py::_restore` |
| Provider errors/timeouts/malformed output contained | ✅ | `tests/unit/test_ollama_provider.py`, orchestrator tests |
| `auto` fallback labelled as fallback | 🟡 | unit test with unreachable host only |
| API endpoints | ✅ | `tests/integration/test_api.py` + acceptance |
| Streamlit UI (`ui/streamlit_app.py`) talking to API | 🟡 | headless `AppTest` (page load, send, conflict display) + real server health check; **no real-browser session** |
| Voice: transcribe → edit → submit | 🟡 | synthesized audio only (`say` → WAV → `tiny.en`), one utterance; **no real microphone**, no `st.audio_input` test |
| Second UI (`ui/views/*`, `backend.py`, `theme.py`, `evaldata.py`, `components.py`, `.streamlit/config.toml`) | ❔/❌ | unknown author, never run, bypasses persistence, fails lint/types, restyles the verified UI via `.streamlit/config.toml` |

## D. Documentation consistency
| Item | Status |
|---|---|
| `README.md` accurate on commands, limits, test count (426) | ✅ except `.env` / mypy remarks above |
| `docs/APPLICATION.md` line 20 ("in-memory only") | ❌ contradicts appended persistence section |
| `../PROJECT_STATUS.md` line 37 ("in-memory only") | ❌ contradicts row 7 |
| `docs/REPRODUCING.md` code-version caveat | ✅ accurate |
| `docs/ACCEPTANCE_REPORT.md` | ✅ matches logs (21/21; 14/21) |
| Manuscript vs evidence | 🟡 see FINAL_RESEARCH_AUDIT §7 (overclaims: "release", "114 templates", validation safety effect) |

## E. Artifact integrity
| Item | Status |
|---|---|
| Frozen dataset untouched | ✅ (mtimes 11 Nov; manifest md5 unchanged from sprint start check) |
| Experiment artifacts untouched by audit | ✅ (read-only) |
| Per-run code identity recorded | ❌ no VCS, no code hash in `config.json` |
| `experiments/superseded/` clearly labelled | ✅ README.txt |
| `experiments/runs_postfix/` included in generated reports | ❌ prose only |

## F. Recommended actions before declaring handover complete (owner decisions; none applied)
1. `git init` + commit; add code hash to every run config; rerun LLM evaluations on the final code.
2. Decide the fate of the second UI files (move to a quarantine folder or adopt + fix + test them); until then keep README's note.
3. Run `uv lock`; correct `.env.example` wording (or load it); fix the two "in-memory only" sentences.
4. Qualify the validator-ablation wording in manuscript/readiness/evidence files; remove "release" and "114 templates" claims; disclose the two few-shot/test overlaps.
5. Test one real-microphone round trip in a browser and a second-machine install before claiming either works.

**Overall:** the software can be handed over as a *research prototype that is demonstrable in rule mode*. It is
**not** a finished, publication-ready research package.
