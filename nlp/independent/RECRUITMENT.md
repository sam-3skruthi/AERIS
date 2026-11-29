# Recruitment — who is needed, and what to say to them

**Status: template. Nobody has been approached.** Fill in the bracketed fields before sending
anything. Give every person `CONSENT_AND_PRIVACY.md` before they start.

## Who is needed

| Role | How many | Must not be | Time |
|---|---|---|---|
| Contributor (Study 1) | 3–5 | a member of the project team; anyone who has seen the benchmark, its templates or the system's prompt examples | 30–60 min each |
| Annotator (Study 1) | 2 | the person who wrote the instructions they are judging | ~4 h |
| Annotator (Study 2) | 2 | — | ~8–12 h each, 653 and 643 items |
| Adjudicator | 1 | either annotator on the items being adjudicated | ~2 h |

One person may hold more than one role across the two studies, as long as they never judge their
own writing and never adjudicate their own judgements. Record who did what in
`contributors.csv`; this is the evidence that the set is independent of the project team.

**Why the exclusion matters.** The whole point of Study 1 is wording nobody on the project chose.
A contributor who has seen the benchmark's 105 templates cannot un-see them, and their sentences
would quietly drift back towards the phrasing already tested. If someone has seen the material,
they can still annotate — just not write.

## What contributors are told, and what they are not

They receive `CONTRIBUTOR_BRIEF.md` and `scenarios.csv`. The brief lists what the system can
represent, because asking people to guess that would test mind-reading rather than language.

They are **not** given example sentences, the benchmark, the prompt, or any system output. Do not
improvise examples when answering their questions. If someone asks "is this the sort of thing you
want?", the answer is "write it the way you would actually say it" — not a model sentence.

## Note you can send

> Subject: 45 minutes of help with a university research project on drone mission software
>
> Hello [name],
>
> I am working on [project / module] at [institution]. We have built a research prototype that
> reads typed instructions for a drone mission and keeps a structured record of what the mission
> is. We need to find out whether it copes with the way people actually write, rather than with
> phrasing we invented ourselves — so we need instructions from people who have not seen any of
> our examples.
>
> It takes about 45 minutes. You would pick a few short situations from a list and write what you
> would type to the system — four to six instructions each. There is no right answer and nothing
> is timed. You do not need any drone or technical background.
>
> Nothing you write is used to fly anything; this is a research prototype that only edits a record.
> We would collect the sentences and a one-line description of your background, no personal
> details, and your work would be referred to by a code such as C1. Taking part is voluntary and
> you can stop at any point. I have attached the information and consent sheet.
>
> [If relevant: payment or credit.] Would you be willing to help? Happy to answer questions first.
>
> [name, role, contact]

## Note for annotators

> We need someone to read short drone-mission instructions and answer a fixed checklist about each
> one — roughly, "does this sentence mean what our records say it means?". It is detailed work:
> [653 / 643] items for the benchmark audit, or about 150 for the smaller study. Expect [8–12 / 4]
> hours, best split across several sittings.
>
> You will not see the system's output or the other annotator's answers; that is deliberate, so the
> two judgements stay independent. Some items repeat on purpose, as a consistency check — please
> just answer each one as you find it. Your individual accuracy is not reported and is not used to
> assess you.
>
> [Information and consent sheet attached.]

## Order of work

1. Ethics or data-protection sign-off; insert the contact name here and in the consent sheet.
2. Approach contributors; collect consent **before** any writing.
3. Collect dialogues into `independent/collected/` (one CSV per contributor); record each person in
   `contributors.csv`.
4. **Freeze Study 1 before any system is run on it**, and record the freeze.
5. Build blind annotation sheets (`scripts/independent_build_sheet.py`), annotate, then
   `scripts/independent_agreement.py`, then adjudicate.
6. Study 2 runs independently: hand out `human_audit/assignment/annotator_{1,2}.csv`, keeping
   `gold_key.csv` and `*_key_PRIVATE.csv` away from annotators, then
   `scripts/human_audit_agreement.py`.

Only after step 4 may the system be run on Study 1 data, once, with the code frozen. Running it
earlier and then adjusting anything turns the only uninspected data the project has into
development data.
