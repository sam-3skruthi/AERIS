> **Current paper (2026-11-26): `AERIS_conference_paper.pdf`; upload `AERIS_overleaf.zip` to Overleaf (main file `main.tex`).**
> The files described below (`AERIS_manuscript_final.pdf`, `source/`, abstract and cover-letter drafts) are the
> **earlier version: do not submit them**. They lack the authors and contain a wrong sentence about ReacTOD.

# Submission package

**Not ready to submit.** The author block is unconfirmed, no venue is chosen, there is no human
validation, and the evaluated code has known defects. Nothing has been submitted or attested.

| File | Content |
|---|---|
| `AERIS_manuscript_final.pdf` | 7-page IEEE conference-format paper |
| `source/` | `manuscript.tex`, `references.bib`, `generated/table_main.tex`, `IEEEtran.cls`, `IEEEtran.bst` |
| `abstract_and_keywords.md` | text for a submission system |
| `cover_letter.md` | draft with blanks for the authors |
| `data_code_availability.md` | availability statement; valid only after publication |
| `reproducibility_statement.md` | versions, hashes, commands |
| `limitations_statement.md` | limitations |
| `venue_options.md` | venue options; none selected |

There are no figure files: the paper has tables only. `IEEEtran.cls` and `IEEEtran.bst` (V1.8b) are
third-party files distributed under the LaTeX Project Public License, taken from the Tectonic bundle.
`references.bib` keeps its original name so the sources match `nlp/paper/`.

## Build
From `source/`:
```bash
mkdir -p out && tectonic -X compile manuscript.tex --outdir out
```
Tectonic may need network access once to fetch standard LaTeX packages. Only Tectonic was used; the
sources were not compiled with pdfLaTeX or checked with IEEE PDF eXpress.

## Authors must supply before submission
Names, order, affiliations, e-mail addresses, corresponding author, any student identifiers (one
unresolved conflict), funding, conflicts of interest, venue declarations, and venue-required
anonymisation.
