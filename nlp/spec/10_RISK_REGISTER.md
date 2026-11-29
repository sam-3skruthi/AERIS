# Risk Register

| Risk | Impact | Mitigation |
|---|---|---|
| LLM hallucinates entities | High | Strict schema, state-grounded prompt, deterministic validation |
| Ambiguous references are guessed | High | Unique-candidate resolver; otherwise CLARIFY |
| Synthetic dataset too easy | High | OOD, hard-conflict, long-context tests and human audit |
| Leakage between train/test | High | Split by full scenario/dialogue and hold out templates/entities |
| LLM baseline unfairly advantaged | Medium | Same parser schema, same test set, explicit input-condition definitions |
| Rules overfit current scenarios | Medium | Keep rules domain-general and add unseen phrasing |
| Large local model too slow | Medium | Configurable small model, quantized runtime, benchmark latency |
| State schema becomes too complex | Medium | MVP schema with extension points; add fields only with a test-backed need |
| Research claim becomes too broad | High | Keep title/problem focused on multi-turn mission state and conflict handling |
| Hidden dependence on internet APIs | Medium | Local-first architecture and provider interface |
