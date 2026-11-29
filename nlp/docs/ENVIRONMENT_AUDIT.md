# Environment Audit

Two machines have been used. Everything below the "Machine 1" heading is the original
2026-09-20 audit, preserved verbatim because the historical experiment timings were measured
there. **Machine 2 is the current one.** Never pool latency figures across the two.

## Machine 2 — current (recorded 2026-11-29, Phase 4)

| Item | Value |
|---|---|
| OS | macOS 26.6 (`macOS-26.6-arm64-arm-64bit`) |
| CPU | Apple M5 |
| RAM | 24 GB unified memory |
| GPU | Apple integrated (unified memory); no CUDA |
| Python | 3.12.15 (project venv) |
| Package manager | uv, with `uv.lock` pinning 322 packages |
| Ollama | **installed**, `/opt/homebrew/bin/ollama`; server started with `ollama serve` |
| Models present | `qwen3:4b` (2.5 GB), `qwen3:14b`, `qwen3.5:9b` |

### Model identity, checked against the historical runs

| | Historical test runs | Machine 2 |
|---|---|---|
| Model | `qwen3:4b` | `qwen3:4b` |
| Digest | `359d7dd4bcdab3d8…` | `359d7dd4bcdab3d8…` — identical |
| Quantisation | Q4_K_M GGUF | Q4_K_M GGUF |
| Prompt v2 sha256 | `482cc7e8d803dc08…` | `482cc7e8d803dc08…` — identical |
| Temperature / seed | 0.0 / 20260922 | 0.0 / 20260922 — identical |

Verified by comparing the Phase-4 run manifests with
`experiments/runs_fullsplit/20261125T154024Z_llm_test/config.json`.

### What changed because of this machine

Machine 1 could not run the model at evaluation scale, and three handovers recorded the
development-split model evaluation as impossible. On Machine 2 it is routine: measured throughput
is roughly **2.9 s per turn** with one system running, so a 1,573-turn development split takes
about 75 minutes per system. Running two systems at once is much worse than twice as slow — the
model server contends badly, and the observed aggregate rate fell by about 4x. **Run one system at
a time.**

The Phase-4 development evaluation (`docs/PHASE4_DEV_LLM_EVALUATION.md`) was produced here.

### Reproducibility consequences

- Latency and wall-clock numbers from Machine 1 and Machine 2 are **not comparable** and must never
  be pooled or compared as a speed benchmark.
- Everything deterministic — schema, engine, validator, resolver, dataset generation, rule
  interpreter, every replay and audit — is machine-independent and reproduces identically on both.
- The 2026-09-20 note that Ollama was unavailable is **superseded** for Machine 2 only. It remains
  the correct record of why the historical protocol used a stratified subsample.

## Machine 1 — original (2026-09-20), preserved as the record for the historical runs


Per `spec/06_AGENT_TASK_PROMPTS.md` Prompt 1.

## Development machine

| Item | Value |
|---|---|
| OS | Windows 11 Home 10.0.26200 |
| CPU | Intel Core i3-1005G1 @ 1.20 GHz (2 cores / 4 threads) |
| RAM | 8 GB (7.75 GiB usable) |
| GPU | Intel UHD (integrated, 1 GB shared); **no CUDA** (`torch.cuda.is_available() == False`) |
| Python | 3.13.7 (`py -0p`: only 3.13 installed) |
| Package manager | uv 0.10.9, pip 26.2.1 |
| git | 2.53.0.windows.1 — repository was **not** initialised; now `git init` at `drone/` |
| Ollama | **not installed** |
| Globally installed (system site-packages) | pydantic 2.12.5, pytest 9.1.1, fastapi 0.135.1, numpy 2.3.5, pandas 2.3.3, torch 2.11.0 (CPU), transformers 5.15.0 |

The project uses its own venv (`nlp/.venv`), so global packages are irrelevant
except as evidence that the stack installs on this Python.

## Implications for the specification

1. **LLM runtime (spec: Ollama + Qwen3-4B-Instruct-2507).** A 4B model at Q4
   quantisation needs ~2.5–3 GB RAM and will run, but at single-digit tokens/s
   on this CPU. Structured-output parsing of a ~1–2 k-token prompt per turn is
   feasible for smoke tests, not for 10 k-turn benchmarks × multiple runs.
   → Keep the provider interface model-agnostic; decide default dev model
   (smaller local model vs hosted API) before the parsing task (audit Q8).
2. **Transformer baseline.** CPU-only fine-tuning restricts B1 to small
   encoders (MiniLM/DistilBERT-class) on a few thousand turns; hours, not
   minutes. Acceptable for a research baseline; document runtime.
3. **Evaluation protocol.** `04` §6 (≥3 runs for LLM systems over the full
   test set) is infeasible here → stratified LLM subsample (audit Q7) or
   external compute.
4. **Everything deterministic** (schema, engine, validator, resolver, dataset
   generation, rule baseline, metrics) runs comfortably on this machine and is
   the bulk of Phase 1 engineering. Nothing blocks the next several tasks.

## Verified in this session

See the initialization report / `PROJECT_STATUS.md` for the exact commands and
results of `uv venv`, `uv pip install -e ".[dev]"`, `pytest`, `ruff`, `mypy`.
