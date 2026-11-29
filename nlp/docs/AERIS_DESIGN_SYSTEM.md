# AERIS design system — pure-black aerospace operations interface

Source of truth in code: `src/missionstate/ui/aeris/theme.py` (tokens + CSS) and `.streamlit/config.toml`.

## Tokens
| Role | Hex |
|---|---|
| Main canvas | `#000000` |
| Panel surface | `#111111` |
| Elevated surface | `#181818` |
| Border | `#292929` |
| Primary text | `#F5F5F5` |
| Secondary text | `#A1A1AA` |
| Accent (cyan) | `#22C5D8` |
| Success | `#35B58A` |
| Warning | `#E9AE50` |
| Error / conflict | `#E16B72` |

Navy is not used anywhere. No gradients, glows, animation, gaming/HUD motifs, fake telemetry, fake maps or decorative aircraft.

## Typography and spacing
System sans-serif for text; the system monospace stack for ids, versions and raw values. Panel headings are small, upper-case, letter-spaced secondary text with a 1 px border. Rows are 5 px padded with 1 px separators; panels use 8 px radius; page gutters follow Streamlit's layout (columns stack on narrow screens).

## Components
| Component | Class | Use |
|---|---|---|
| Status chip | `aeris-chip` (outlined, colour = meaning) | operator-facing status, validation outcome, transition outcome, entity status |
| Key/value rows | `aeris-row` | context, inspector, detail panels |
| Message bubbles | `aeris-msg op/sys` | conversation (operator right-shifted, system left) |
| Banner | `aeris-banner` (warning border) | pending clarification question |
| Stage card | `aeris-stage` | the five pipeline stages in Validation Center |
| Note / warning note | `aeris-note`, `aeris-warn` | honest limitations, scope reminders |

## Colour semantics (never reused for decoration)
Success = committed / valid / active; cyan = informational (no change, interpreter chip); warning = needs clarification, unsupported, not understood, overridden; error = rejected conflict, active restriction, internal error; secondary grey = not reached / cancelled / not applicable.
Validation outcome and transition outcome are **always separate chips** because they are separate decisions.

## Navigation
Six destinations as a horizontal tab strip (a styled `st.radio`, key `page`): Command Workspace, Mission Overview, Mission State, Validation Center, Mission History, Research & Evaluation. Session controls live in the sidebar.

## Safety rule for markup
Every dynamic string (operator text, LLM output, ids, messages) is HTML-escaped through `components.esc` before reaching `unsafe_allow_html`. Test: `test_instruction_text_is_html_escaped`.
