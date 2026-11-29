# Post-negation-fix evaluation (2026-11-27). New runs; no historical output was modified.

| folder | what it is |
|---|---|
| `20261127T133949Z_rules_test` | rule interpreter, full test split, fixed code |
| `20261127T133950Z_rules_nocontext_test` | same, no context |
| `20261127T134011Z_posthoc_replay_saved_llm_outputs` | saved 2026-11-25 model outputs replayed through the fixed deterministic core (no model calls) |

Reproducibility: base commit `77ef1be` + `source_vs_77ef1be.patch` (the source tree at run time; the run
manifests record `git_dirty_in_src_scripts: true` and a source-tree SHA-256). Later edits in this session touch
`src/missionstate/ui/` and add `hold off` to the negator list (`context/negation.py`). With that final code the two
rule runs reproduce with 0 differing turns and the replay gives the same counts;
`source_final_vs_77ef1be.patch` is the final source.

Attribution check: the unmodified `77ef1be` source reproduces both stored 1,569-turn rule runs
(`runs_final`, commit `013ea82`) with 0 differing turns, so the differences are due to this sprint's changes
(negation safeguard **and** the dropped-qualifier checks; the two are not separated by this run).

## Counts (as run -> fixed)
| system | unsafe /300 | wrong commits | false rejections /1173 | state exact /1569 |
|---|---|---|---|---|
| rules | 13 -> 10 | 111/300 -> 98/287 | 886 -> 896 | 0.3646 -> 0.3665 |
| rules, no context | 8 -> 5 | 96/269 -> 83/256 | 912 -> 922 | 0.3576 -> 0.3595 |
| P-LLM (post-hoc replay) | 20 -> 19 | 212/646 -> 201/635 | 547 -> 557 | 810 -> 811 |
| B2 (post-hoc replay) | 2 -> 2 | 170/568 -> 159/557 | 607 -> 618 | 792 -> 792 |

No previously state-exact turn became wrong in any of the four comparisons. Nearly every removed commit was
a wrong commit turned into a refusal, so false rejections rose. One P-LLM turn (D01107.t05) became a new
(wrong) commit because an earlier refusal changed the dialogue context.

## Limits
**Not a held-out result.** The fix was designed after the failing test-split cases had been read, and the
negator word list was checked against the benchmark's utterances. Do not report these numbers as
generalisation. The language model was not re-run.
