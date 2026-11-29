# data/ (git-ignored contents)

| Dir | Contents |
|---|---|
| `raw/` | Seed resources: entity lexicons, template banks, any external reference material (e.g. CityNav language samples, cited only). |
| `interim/` | Structured scenarios + gold states/transitions **before** language realization. This is the ground truth. |
| `processed/` | Realized dialogues (gold + utterances), validated by replay. |
| `splits/` | train / validation / test / hard-conflict / OOD / long-context, split by whole dialogue with recorded seed. |

Every generated artifact must carry generation metadata (generator version,
seed, template/prompt ids, model + version + date for any paraphrase model).

| `frozen/` | **Committed** frozen audit artifacts, never regenerated in place: `pilot_v1/` (generator 0.1, schema v1), `pilot_v2_draft/` (0.2, draft v2 schema), `pilot_v3/` (0.3, protocol rev. 1), `pilot_v4/` (0.4, rev. 2), `pilot_v5/` (0.5, rev. 3), `pilot_v6/` (0.6, allocation), `pilot_v7/` (0.7, rev. 3, seed 20260922, OOD grounding; includes `human_audit_sheet.md` and `allocation_trace.json`). Rejected final candidates are kept outside `frozen/` under `processed/`: `final_v1_candidate` (0.4, 161 duplicates), `final_v1_candidate_gen06` (0.6, 2 realization leaks) — never use them. Each validates only against its own generator version. `processed/final_v1_candidate/` (git-ignored) is the failed 0.4 run — never use it. |
