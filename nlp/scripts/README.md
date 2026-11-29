# scripts/

CLI entry points. Each is added with the task that needs it.

| Script | Purpose |
|---|---|
| `export_schema.py` | Regenerate the committed JSON Schema for `mission-state/v1` |
| `generate_dataset.py` | Deterministic dataset generation (`--seed --dialogues --out [--schedule uniform|weighted]`) |
| `validate_dataset.py` | Automatic validation + markdown report (`--data --report`) |
| `audit_dataset.py` | Gold/realization audit chain for a sample (`--data --sample --out`) |
| `capacity_report.py` | First-turn capacity analysis / generation guard (`--rounds --schedule --samples --out`) |
| `dry_run_allocation.py` | Allocate every first turn of a schedule without building dialogues; per-pool headroom (`--seed --dialogues --schedule [--enumerate] --out`) |
| `plan_scaling.py` | Executable scaling plan from measured yields (`--data --out [--rounds]`) |
| `human_audit_sheet.py` | Deterministic stratified human-audit review sheet (`--data --seed --out`) |
