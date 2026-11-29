# AERIS frontend — acceptance record

> **Superseded 2026-11-27** for sections A and B (earlier six-page UI). Current record:
> `docs/SPRINT_HANDOVER_2026-11-27.md`. The manual microphone test (section C) is still outstanding.


Legend: ✅ executed and passed in this mission · 🟡 partially evidenced · ❌ not done · 👤 needs a human at a keyboard/microphone.

## A. Automated (real Streamlit script + real API subprocess + temporary SQLite)
`tests/integration/test_aeris_ui.py` (10 tests) — all ✅ at the last full run:
| Test | Proves |
|---|---|
| `test_all_six_destinations_render_real_data` | all six pages render without exception on a session with tasks, UAV, constraint, conflict; metrics, tabs, stage text come from real data |
| `test_text_command_goes_through_backend_and_ui_shows_real_result` | typed command → backend state changed (v1, survey task) and the UI shows the real response |
| `test_conflict_is_displayed_and_does_not_mutate_state` | rejected conflict shown with type; backend version unchanged |
| `test_ambiguity_banner_and_unsupported_label` | clarification banner with the question; unsupported labelled; state unchanged |
| `test_no_duplicate_submission_on_reruns` | extra reruns do not resend; history length stays 1 |
| `test_example_button_uses_real_pipeline` | example buttons call the backend |
| `test_instruction_text_is_html_escaped` | `<script>` input is escaped |
| `test_session_resumes_after_api_restart` | API process restarted on the same DB; UI shows persisted history and continues |
| `test_backend_unavailable_is_reported_and_research_still_works` | dead API → clear error; Research page works offline |
| `test_session_switch_does_not_silently_replace` | explicit switch; old session intact |
Plus `tests/unit/test_aeris_view_models.py` (7 tests: stages for committed / conflict / clarification / unsupported / not-interpreted, diff lines, names/rows, research-run classification) and `scripts/acceptance_test.py` steps 13–13d.

## B. Real browser (Claude in-app browser pane, Chromium, viewport emulated 1440×900), rules interpreter, private instance on ports 8100/8600
| Check | Result |
|---|---|
| Page loads, pure-black theme, brand, API/interpreter chips | ✅ seen |
| **Typed "Survey Zone A." with real keystrokes in the composer and Enter** → committed, left panel shows T-1 / Zone A, inspector shows interpretation → resolution → validation → transition (v0→v1) | ✅ seen |
| Validation Center (5 stage cards, filters, conflict analysis, filtered table) on a 7-turn session | ✅ seen |
| Research & Evaluation (provenance classes, scopes, incomplete-run warning) | ✅ seen |
| Mission Overview (metrics, pending-clarification banner, recent events, honest "no map" note) | ✅ seen |
| Mission State (version slider, Tasks table) | ✅ seen |
| Mission History, Command Workspace banner state, Advanced JSON, narrow/mobile widths | 🟡 covered by AppTest only, not inspected by eye |
| Screenshots were viewed in the browser tool; **no screenshot files were saved** | ❌ |
A defect found by this inspection and fixed: a UAV's `kind` metadata leaked into the task `parameters` (regression test added).

## C. Voice
| Check | Result |
|---|---|
| Whisper `tiny.en` transcribes a **synthesized** (`say`→16 kHz WAV) utterance "Survey Zone A." | ✅ (earlier in the mission; acceptance step 12) |
| Edited transcript submitted through the API as `input_source=voice`, raw transcript preserved, same pipeline | ✅ |
| Voice code path in the AERIS UI (expander, editable text area, submit, discard) | 🟡 code reviewed, widget not drivable by AppTest |
| **Browser microphone permission, recording control, real speech** | ❌ 👤 **not verified** |

### Manual microphone acceptance test (👤 do this once; ~5 minutes)
1. `scripts/run_app.sh` (needs `.[speech]`); open http://localhost:8501 in Chrome/Safari.
2. Command Workspace → expand **Voice input**; click the microphone control; **allow** the browser permission prompt.
3. Say "Survey Zone A.", stop. Expect: spinner "Transcribing locally…", then an editable transcription box (first run downloads the `tiny.en` model).
4. Change the text to "Survey Zone D." and click **Submit transcription**.
5. Expect: operator bubble marked "· voice", a system reply, the new task in the left panel. In Mission History the row's *source* = voice and "Raw transcript" shows the original, unedited text.
6. Negative checks: say something unintelligible → edit/discard works, nothing is committed without pressing Submit; deny the microphone permission → the widget reports it and typed input still works; stop `faster-whisper` (uninstall) → a red "Voice transcription unavailable" message, typed input still works.
Record pass/fail here and in `docs/FINAL_HANDOVER_CHECKLIST.md`.

## D. Qwen3-4B through the UI
The UI renders whatever the backend returns, including `NOT_UNDERSTOOD` when Ollama is down and clarification when the model omits a target. LLM mode has **not** been driven through the browser; the LLM acceptance results are in `docs/FINAL_PROJECT_COMPLETION_REPORT.md`.
