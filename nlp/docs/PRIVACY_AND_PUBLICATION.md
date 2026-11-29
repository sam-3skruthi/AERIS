# Privacy audit and publication options (2026-11-26)

This report names files and commits only. **It deliberately contains no personal values.** The original
lines are kept locally in `nlp/var/AUTHOR_CONFIRMATIONS_PRIVATE.md` (git-ignored; do not share).

## 1. Method and limits
`nlp/analysis/privacy_scan.py` scanned every blob in every commit tree on `main`, up to commit
`60ac5d9`, plus commit messages and author fields. Screenshots were inspected by eye. The search is
pattern-based: it can miss personal data written in other forms. The compressed text streams of the PDF
were not scanned by pattern; the pages were read and show no personal data.

## 2. Files and commits containing personal information (history up to `60ac5d9`)
The final local commits redact the co-author name and student identifiers from the **current** files.
**History up to `60ac5d9` still contains them.** Username paths in historical records were left in place.

| kind | file | introduced | every commit whose tree contains it |
|---|---|---|---|
| account handle | `nlp/docs/PROJECT_COMPLETION_BASELINE.md` | `58febf8` | 12: 58febf8 aec96f2 2233920 100c1a7 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| co-author name | `nlp/docs/RESPONSE_TO_MENTOR.md` | `2b2ecf7` | 8: 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| local username (not in a path) | `nlp/FINAL_RESEARCH_AUDIT.md` | `6005761` | 17: 6005761 909082b 013ea82 f5b192a c0371f8 58febf8 aec96f2 2233920 100c1a7 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| local username in a path | `nlp/docs/B1_FEASIBILITY.md` | `e742ff6` | 2: e742ff6 60ac5d9 |
| local username in a path | `nlp/docs/FINAL_DATASET_GENERATION_REPORT.md` | `6005761` | 17: 6005761 909082b 013ea82 f5b192a c0371f8 58febf8 aec96f2 2233920 100c1a7 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| local username in a path | `nlp/docs/HUMAN_AUDIT_PROTOCOL.md` | `6005761` | 17: 6005761 909082b 013ea82 f5b192a c0371f8 58febf8 aec96f2 2233920 100c1a7 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| local username in a path | `nlp/docs/PROJECT_COMPLETION_BASELINE.md` | `58febf8` | 12: 58febf8 aec96f2 2233920 100c1a7 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| local username in a path | `nlp/experiments/logs/ollama_server_session.log` | `6005761` | 17: 6005761 909082b 013ea82 f5b192a c0371f8 58febf8 aec96f2 2233920 100c1a7 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| local username in a path | `nlp/experiments/superseded/prefix_llm_nocontext_CRASHED_log.txt` | `6005761` | 17: 6005761 909082b 013ea82 f5b192a c0371f8 58febf8 aec96f2 2233920 100c1a7 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| student identifiers (two conflicting) | `PROJECT_STATUS.md` | `e1b5971` | 7: e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| student identifiers (two conflicting) | `nlp/docs/FINAL_HANDOVER.md` | `60ac5d9` | 1: 60ac5d9 |
| student identifiers (two conflicting) | `nlp/docs/FINAL_HANDOVER_CHECKLIST.md` | `2b2ecf7` | 8: 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| student identifiers (two conflicting) | `nlp/docs/FINAL_PROJECT_AUDIT.md` | `2b2ecf7` | 8: 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| student identifiers (two conflicting) | `nlp/docs/KNOWN_LIMITATIONS.md` | `2b2ecf7` | 8: 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |
| student identifiers (two conflicting) | `nlp/docs/RESPONSE_TO_MENTOR.md` | `2b2ecf7` | 8: 2b2ecf7 e1b5971 fbb09e6 a444454 9a5b70c c3f57c9 e742ff6 60ac5d9 |

Commit short hashes are listed oldest first. The final-pass commits made after `60ac5d9` still contain
the username paths and the account handle in the historical files above, but not the name or identifiers.

**Commit metadata:** every commit's author and committer is the account handle with the placeholder
address `noreply@local`. No real e-mail address was found in history content, messages or author fields.

**Not personal data (false positive):** an IP-like match in `nlp/uv.lock` is a package version number.

**Secrets:** no API key, token, private key, SSH key or bearer/password pattern was found.

**Screenshots:** the six PNGs show only symbolic missions. `aeris_6_research_evaluation.png` is **out of
date** (taken before the full-split runs).

## 3. Committed logs
| file | size | contents | recommendation |
|---|---|---|---|
| `experiments/logs/ollama_server_session.log` | 2.28 MB, 23,800 lines | 18 minutes (2026-11-23, 21:15–21:33 +05:30) of the local model server: 14 lines with username paths (model files, install and model directories); server settings (loopback host, empty proxy fields); hardware (Apple M5, memory sizes); model metadata including the model's built-in chat template and the server's built-in example prompt; request lines (method, path, status, timing), all from 127.0.0.1, including one model pull. Request-body logging was off, and no mission text or user prompt was found (keyword search). No token or key found | **Exclude** from publication. No result or document depends on it |
| `experiments/superseded/prefix_llm_nocontext_CRASHED_log.txt` | 1.9 KB | crash traceback with 10 username paths | **Redact paths, keep** (evidence of a crashed run) |
| `experiments/logs/P-LLM_…log`, `B2_…log` | ~1 KB each | progress counters | keep |
| `experiments/logs/acceptance_rules_final.log`, `acceptance_llm_…log` | <2 KB each | check names, test instructions, library warnings with timestamps and a thread id | keep |

(Paths relative to `nlp/`.)

## 4. Option A — publish the original history
Keeps every hash that run records cite and the timing evidence for the pre-declared endpoint.
**Risks:** publishes a co-author's name beside two conflicting student identifiers (a third party's data;
their consent is needed); the local username and machine details; the 2.3 MB server log; nine files of
unknown authorship with no right to redistribute; and the account handle on every commit. Deleting later
does not reliably remove published data (clones, forks, caches). Redacting only the latest commit does
**not** protect any of it. **Not recommended**, including for a private repository that might later be
made public or shared.

## 5. Option B — publish a sanitized history (recommended)
`nlp/analysis/make_publication_copy.py` builds it in a separate directory by fetching from this
repository and filtering **only the new one**. It configures no remote, removes the server log, the nine
UI files and the old theme file from every commit, redacts the personal terms, replaces author identity
(dates unchanged), purges unfiltered objects, adds `PUBLICATION_NOTES.md` with an old→new commit map,
and scans every remaining object.

**Costs:** commit hashes change; recorded source-tree hashes cannot be recomputed in the copy; the
original remains the authoritative provenance record; some documents mention files that are absent.
**It does not solve:** licensing, authorship, or any scientific limitation.
The build and test results for the final copy are in `docs/FINAL_HANDOVER.md`.

## 6. Proposed safe publication procedure (do not run until the decisions in section 7 are made)
1. Authors make the decisions below, including the co-author's consent to anything naming them.
2. Rebuild the copy from the final commit if anything changed (new empty directory), and require `VERIFICATION: PASS`.
3. In the copy: run the tests, `ruff` and `mypy`; run the privacy scan; review `PUBLICATION_NOTES.md` and the full file list by eye.
4. Resolve ownership and licence. Without a licence, state "all rights reserved" or keep the repository private.
5. Only then give the URL of an **existing, empty** repository, and confirm its owner and intended visibility. Start **private**.
6. From the copy only: add the remote there, push `publication` to the chosen branch with a normal push (never force). **Never add that remote to the original repository.**
7. Verify the remote branch SHA equals the copy's HEAD; make a fresh clone and rescan it.
8. Change visibility only after that review, as the owner's own action. Then update the data-availability statement with the real URL, commit and access terms.

## 7. Decisions required
1. Option A or B (recommended: B).
2. Co-author: confirm the correct identifier and consent for any published personal data.
3. Author names, order, affiliations, e-mails, corresponding author.
4. Commit identity in the published copy: keep the neutral placeholder or use a real attribution.
5. Unknown-authorship UI files: keep excluded, or provide authorship and permission.
6. Licence for code and, separately, for the dataset; or all rights reserved.
7. Whether internal documents (`RESPONSE_TO_MENTOR.md`, internal audits, `CLAUDE.md`, agent prompts under `nlp/spec/`) should be published. They are **not** removed by the sanitizer.
8. Repository (existing URL), owner and visibility: **only after 1–7.**
