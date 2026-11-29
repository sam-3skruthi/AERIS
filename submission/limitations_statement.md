# Limitations statement

1. **Synthetic data.** Template-generated utterances (105 templates); naturalness not checked by people.
   Gold labels come from the project's own resolver, validator and engine, so agreement is internal.
   Gold replay, resolver agreement (7,856/7,856) and byte-identical regeneration are **internal
   consistency checks, not linguistic validation**.
2. **No human validation.** No annotation study, agreement score or independent human-authored
   challenge set.
3. **Negation defect (unfixed).** A prohibition can become a positive task. Four saved full-split
   commits did so: one P-LLM (also an unsafe commit) and three B2 (wrong commits outside the
   unsafe-commit definition). B2's lower unsafe count therefore does not show it is safe. Nine tests are
   expected failures; they are not passing tests.
4. **Evaluation-policy defect (unfixed).** The runner uses the `top_only` validator for all dialogues; 12
   of 252 test dialogues record `strict`. As run: unsafe commits 20/300 (P-LLM) and 2/300 (B2). Post
   hoc with recorded policies: 11/300 and 2/300 (nine P-LLM turns change; no B2 turn). Other harness
   errors cannot be ruled out.
5. **Other defects.** The resolver accepts any string as a UAV name and may discard a time window.
6. **Weak performance.** P-LLM state match 0.516; false rejection 547/1,173; wrong commits 212/646;
   clarification F1 0.007.
7. **Context result is narrow.** Only per-turn state agreement on targeted subsets improves; the overall
   difference is not significant and unsafe commits are more frequent with context. The endpoint was
   declared in an internal record, not preregistered. The safety analysis is post hoc, clustered in few
   templates and labelled by one analyst.
8. **B1** is complete (283 turns) but is not a controlled comparison (no examples; different prompt and
   limits). It matched 0 of 223 state-changing turns and scored below copying the input.
9. **Scope.** One model, one seed, one prompt; teacher-forced evaluation. Symbolic missions only: no
   flight control, path planning, obstacle avoidance, vision, multi-agent learning, simulation or
   physical UAV deployment. No operational readiness or generalisation is claimed.
10. **Not verified:** clean installation on a second machine, browser acceptance, microphone input and
    live-model application acceptance at project close.
11. **Literature review** is not systematic (9 works, 4 in full text).
