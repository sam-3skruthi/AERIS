# AERIS final handover (2026-11-26)

Labels: **[V]** completed and verified · **[NIV]** completed, not independently verified ·
**[NC]** not completed · **[AA]** requires author action.
"Verified" means checked by scripts or re-execution in this project. No second person has reviewed anything.

## Verdict
**Not publication-ready. Not yet safe to publish the original repository.** The paper package is ready
for author review. Submission needs author, venue and evidence decisions. Publication needs the
decisions in `PRIVACY_AND_PUBLICATION.md` section 7.

## 1. Repository and delivery
| item | status |
|---|---|
| GitHub URL | none; no remote configured; deliberately not requested yet |
| Branch | `main` |
| Final local commit | the commit containing this file (`git log -1`); previous: `6bf4484` |
| Remote commit / SHA match | not applicable |
| Push | **[NC]** nothing pushed; no remote created |
| Original history rewritten | no |
| Option B sanitized copy | **[V]** built by `analysis/make_publication_copy.py` into `../drone-publication` from the final commit; its HEAD is recorded in `nlp/var/publication_copy.json` (a commit cannot contain its own copy's hash) |

## 2. Deliverables
- Manuscript PDF `nlp/paper/AERIS_manuscript_final.pdf` (7 pages), SHA-256 `8a7384cd1f6faa0feb3bd66e9f40858bb9cd9c503f38fbb2de72161300eb30f1`
- LaTeX source `nlp/paper/manuscript.tex`
- Submission package `submission/` (source, abstract, cover-letter draft, availability,
  reproducibility and limitation statements, venue options). **[V]** copies are byte-identical to
  `nlp/paper/`; the packaged source builds alone in a separate folder (7 pages).
- READMEs `README.md`, `nlp/README.md` **[NIV]** (commands for installation, Ollama and launch were not re-executed).
- Privacy report `docs/PRIVACY_AND_PUBLICATION.md` · UI inventory `docs/UI_FILE_INVENTORY.md` ·
  B1 report `docs/B1_EVALUATION_REPORT.md`

## 3. Test and tool results (original repository)
| check | result |
|---|---|
| `pytest -q` | **[V]** 503 passed; **9 expected failures** (open negation defect, not passes); 0 failures |
| negation file with `--runxfail` | 9 failed, 1 passed |
| `ruff check .` / `mypy src` / `uv lock --check` | pass / 81 files clean / pass (`analysis/`, `scripts/` not type-checked) |
| sanitized copy without the 9 UI files (trial build from `6bf4484`) | 503 passed, 9 expected failures; ruff and mypy pass. Same Python environment, not a clean install |

## 4. Dataset and experiments
- **[V]** Validator: 0 hard-check issues; resolver agreement 7,856/7,856; 1,260 dialogues regenerated.
  A separate regeneration was **byte-identical** for `dialogues.jsonl` and all three splits (the
  validator alone compares parsed records, not bytes). Frozen data unchanged.
- **[V]** 11/11 runs (2 full-split, 8 `runs_final`, 1 B1) pass completeness. 3,138 model predictions
  replay with 0 mismatches. Five full-split systems replay under the default policy with 0 mismatches.
- **[V]** Recomputed metrics agree with stored metrics (2 + 8 runs); context table rows identical.
- **[V]** Manuscript: 31 claims (first checker) and 49 claims (`analysis/check_manuscript_numbers.py`),
  no drift. **Not covered:** figures quoted from related work, rule/ontology counts, unnumbered prose.
- Historical outputs: the only experiment changes are in the B1 folder, which the run itself completed.
- **[NIV]** All gold labels come from the project's own code. **No human validation exists.**
- **[NC]** Full model runs were not repeated.

## 5. B1: complete **[V]**
283/283 turns from **48 dialogues** (not 283 dialogues); no duplicates or gold drift; manifest generated;
independent re-parse reproduces parsed 283, contract-valid 229, exact 46; recorded prompt and source
hashes match commit `c3f57c9`; **14/14** raw outputs identical on re-inference (spot check, same machine).
**Result:** state match 46/283 (0.163), all on the 60 turns whose gold state is unchanged; **0/223** on
changing turns; copying the input scores 60/283; 54/283 violate the contract; unsafe 1/48 (from rarely
acting). P-LLM 150/283, B2 138/283 on the same turns. Not a controlled comparison.

## 6. Headline results (unchanged)
State match P-LLM 0.516 vs B2 0.505 (p = 0.16); operation accuracy 0.887 vs 0.890; reference resolution
0.404 vs 0.252; pronoun-coreference +0.090 [0.038, 0.141], n = 312, Holm p = 0.003. Unsafe commits as
run 20/300 vs 2/300; post hoc with recorded validator policies 11/300 vs 2/300. Negation: four saved
prohibition-to-task commits (1 P-LLM, also unsafe; 3 B2, wrong but outside the unsafe definition).

## 7. Security, privacy and cleanliness
- **[V, pattern-based]** No API key, token or private key found in history. No secrets, `.env`, database,
  virtual environment or model weights staged or tracked.
- **Original history is not safe to publish:** two conflicting student identifiers (6 files), a
  co-author's name (1 file), local username paths or tokens (7 files), account handle on every commit,
  a 2.3 MB server log, and 9 UI files of unknown authorship. Per-commit table in the privacy report.
- Current files: name and identifiers redacted; username paths remain in historical records. The
  original values are in the git-ignored `nlp/var/AUTHOR_CONFIRMATIONS_PRIVATE.md`; redaction terms in
  the git-ignored `nlp/var/privacy_terms.json`. **Do not share `nlp/var/`.**
- **[V]** Trial sanitized copy: 590 objects scanned, none contains the personal terms; excluded files
  absent from all history; one placeholder author; no remote; evidence, source, tests and paper
  unchanged apart from the listed exclusions. The scan knows only the listed terms and patterns.

## 8. Venue
None identified or chosen. See `submission/venue_options.md` (ICUAS '27: 5 Feb 2027, 8 pages, official
page read; CONECCT 2027: 15 Dec 2026, page limit unverified; IROS 2027: ambitious, call not read).

## 9. Outstanding risks and limitations
1. No human validation; synthetic circular gold. This is the largest scientific risk.
2. Negation can invert prohibitions; resolver accepts arbitrary UAV names and drops time windows (unfixed).
3. Harness ignores per-dialogue validator policy (unfixed); other harness errors cannot be ruled out.
4. Weak results (false rejection 547/1173, wrong commits 212/646, clarification F1 0.007).
5. One model, seed and prompt; teacher-forced; safety analysis post hoc and single-analyst.
6. **[NC]** Clean second-machine install, browser acceptance, microphone, live-model acceptance.
7. Literature review not systematic. References: titles, authors, years re-checked 2026-11-26;
   descriptions of the works' content were not re-checked.
8. One screenshot (`aeris_6`) predates the full-split runs.
9. Internal documents and agent instruction files are still included in both publication options.
10. Paper built with Tectonic only; not checked with IEEE PDF eXpress.

## 10. Author decisions required **[AA]**
1. Publication option A or B (recommended B).
2. Co-author: correct identifier, and consent for any personal data to be published.
3. Author names, order, affiliations, e-mails, corresponding author, funding and conflicts.
4. Commit identity in the published copy.
5. UI files: keep excluded, or establish authorship and permission.
6. Whether code and dataset can be licensed (needs confirmed ownership and permission). None added.
7. Which internal documents to publish.
8. Venue; anonymisation; whether to submit with this evidence at all.
9. After 1-7: the existing repository URL, its owner and visibility.

## 11. Next step toward submission
First make decisions 2, 3 and 8. The most valuable scientific work is a human-authored, human-labelled
evaluation set (protocol in `docs/INDEPENDENT_DATASET_PROTOCOL.md`) with the three defects fixed on the
development split and evaluated on that new data. Without it, expect reviewers to object to circular gold.
Publication follows section 6 of the privacy report.
