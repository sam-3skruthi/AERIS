# Inventory: nine UI files of unknown authorship (2026-11-26)

All are under `nlp/src/missionstate/ui/`. All first appear in the baseline commit `6005761`; no later commit touches them. That commit's author field records who **committed** them, not who wrote them. `docs/PROJECT_COMPLETION_BASELINE.md` §6 records that they appeared during an earlier sprint, were not written by that assistant session, and have no identified author. None contains a copyright, licence, author or source marker (pattern search).

| # | file | lines | SHA-256 (first 16) | purpose | imported by | needed for the research contribution |
|---|---|---|---|---|---|---|
| 1 | `backend.py` | 104 | `25ccbdcca0a17a58` | In-process adapter from Streamlit to the orchestrator; creates its own orchestrator **without** the SQLite store | imported by components.py and all four views | **No** |
| 2 | `components.py` | 186 | `6c01944aa7175e38` | Shared Streamlit widgets (command box, pipeline stage cards, state diff, schematic); needs undeclared `plotly` | imported by the four views | **No** |
| 3 | `theme.py` | 162 | `6a834668a3f987bd` | CSS palette and HTML helpers for the older navy 'AeroNLP' look | imported by components.py and the views | **No** |
| 4 | `evaldata.py` | 42 | `d5e6f4b4f5a367df` | Read-only loaders for datasets and saved runs | **no importer found** | **No** |
| 5 | `views/__init__.py` | 0 | `e3b0c44298fc1c14` | Empty package marker | - | **No** |
| 6 | `views/explorer.py` | 138 | `99203863f62ed6fd` | Page: mission state explorer | **no importer found** | **No** |
| 7 | `views/mission_control.py` | 88 | `3dfd8d969d57abec` | Page: mission control dashboard | **no importer found** | **No** |
| 8 | `views/nlp.py` | 125 | `cc04dd7c3d9d8977` | Page: per-command pipeline inspector | **no importer found** | **No** |
| 9 | `views/validation.py` | 92 | `b665a930d0614660` | Page: conflict detection and validation | **no importer found** | **No** |

## Evidence that none is needed
- The only UI entry point, `ui/streamlit_app.py`, imports `ui.aeris.app`. A search of source, tests, scripts and the start script finds no import of any of the nine from outside the nine.
- The evaluation, dataset, resolver, validator and engine code do not import them, and no reported number depends on them.
- They are excluded from ruff and mypy in `pyproject.toml`, have no tests, and `plotly` is not a declared dependency.
- Test run **without** them: see the sanitized-copy results in `docs/PRIVACY_AND_PUBLICATION.md`.

## One consequence of removing them
Each run records a hash of all `src/**/*.py`, which includes eight of these Python files plus the empty `__init__.py`. A tree without them **cannot reproduce the recorded source-tree hashes** (`e682fdd0…`, `fe9d9a46…`, `5f90a444…`). Those hashes can be checked only against the original repository. All other source files are unchanged.

## Related file
`nlp/.streamlit/config.toml`: its **baseline version** (navy theme) belongs to the same unknown set and was later replaced by the AERIS theme. The current version is part of AERIS; the old one survives only in history.

## Decision (documented; reversible)
- **Original repository:** keep all nine, unmodified. Nothing is deleted.
- **Sanitized publication copy:** **exclude** all nine and the baseline `config.toml` version from every commit, because redistribution rights are unknown and nothing depends on them.
- **Owner action:** if someone can show authorship and permission, they can be restored from the original repository.
