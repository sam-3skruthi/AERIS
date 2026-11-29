# Related-work review (full-text, verified 2026-11-25)

## Method and honesty statement
Records were fetched from the authoritative page for each work (ACL Anthology, arXiv, MIT DSpace) and
the full text was read where reachable. Coverage per work is stated below, because it differs:
"full text" means the paper body was read; "partial" means some later sections came from a
tool-generated summary and are **not** cited in the manuscript; "abstract only" means exactly that.
Fetching was delegated to retrieval agents; every bibliographic field in `paper/references.bib` was
checked field-by-field against the publisher record rather than taken from memory.

| Work | Coverage | Record checked against |
|---|---|---|
| ReacTOD (Lin et al. 2026) | full text of §1–4 + Tables 1–2 verbatim; later sections summarised (not cited) | ACL Anthology 2026.trustnlp-main.21 + arXiv 2605.19077 |
| PEACE (Uysal et al. 2026) | full text | arXiv 2606.00104 |
| STL translation + repair (Ping et al. 2026) | full text through Conclusion | arXiv 2603.27583 |
| UAVGENT (Zhang et al. 2026) | full text §1–7 + App. A–B | arXiv 2602.13212 |
| NeLV (Yuan et al. 2025) | abstract only | arXiv 2510.21739 |
| XR-Uhura (Zagara 2026) | abstract only | MIT DSpace 1721.1/169951 |
| MultiTurnInstruct (Han et al. 2025) | abstract only | arXiv 2503.13222 |
| Turnback DST (Kim et al. 2021) | abstract only | arXiv 2108.12637 |
| MultiWOZ 2.1 (Eric et al. 2019) | abstract only | arXiv 1907.01669 |
| MultiUAV-Plat (Zhang et al. 2026) | selected sections (see the 2026-11-28 appendix) | arXiv 2606.31073 |
| α³-Bench (Ferrag et al. 2026) | selected sections (see the 2026-11-28 appendix) | arXiv 2601.03281 |

**Citation correction applied.** ReacTOD was cited in the earlier draft as an arXiv preprint. The
published record was verified and matches the mentor-supplied citation in every field (title,
all ten authors in order, *Proceedings of the 6th Workshop on Trustworthy NLP (TrustNLP 2026)*,
pp. 342–352, DOI `10.18653/v1/2026.trustnlp-main.21`, ACL, San Diego, July 2026,
ISBN 979-8-89176-418-7). `paper/references.bib` now carries the published record.

**Venue correction applied.** PEACE is **not** in the ICRA main proceedings: its arXiv Comments field
states acceptance to the *ICRA 2026 Workshop on Semantics for Reliable Robot Autonomy*. It is cited as
a preprint with that workshop acceptance noted.

## Comparison matrix
"not stated" means the full text does not state it — which is not the same as the capability being
absent. Columns are the dimensions this work claims to combine.

| Work | Domain / what is controlled | Language interpretation | Multi-turn dialogue state | Reference resolution | Symbolic validation of LLM output | Conflict handling | Typed state + transactions | Execution integration | Evaluation |
|---|---|---|---|---|---|---|---|---|---|
| **This work** | symbolic UAV mission state (no flight) | LLM or rule grammar → typed `TurnSemantic` | yes: salience, pending clarification, per-session store | yes: deterministic, 6-step, asks on ambiguity | yes: 17 rules, 8 conflict classes, outside the model | instruction-vs-mission conflicts, 8 typed classes, reject-not-commit | yes: immutable versions, diffs, commit/no-change/not-applied | none (out of scope) | 1,569-turn synthetic split + per-turn metrics incl. unsafe-commit rate |
| PEACE | PX4 drones in Gazebo SITL | LLM → one typed `MissionPlan` of tool calls | not stated (single free-form instruction) | object grounding to a 3D world model; no coreference | partial: geometric enforcement of motion commands (altitude clamp, geofence abort); schema/mission-rule validation mentioned but mechanism not described | not stated | "typed MissionPlan", but no versioning/commit semantics; idempotency listed as a gap | yes: ROS 2 → MAVLink → PX4 | 108 prompts, qualitative; no metrics or numeric baselines |
| STL translation + repair | low-altitude UAV navigation | LLM → Signal Temporal Logic | not stated; "dynamic task revisions" named as future work | not stated | yes, but of *feasibility*: MILP + IIS localises infeasible subformulas | intra-specification infeasibility ("conflict tuples"); not new-instruction-vs-mission | not stated | MILP trajectories; 1 real flight (DJI M300) | NL2TL 4K test, exact match 98.0% vs 93.3% ablation; repair shown qualitatively |
| UAVGENT | multi-drone formation/tracking, simulation only | LLM supervisor + motion descriptor | partial: stores an intent summary + reference type, operators command mid-mission | not stated (target re-grounding is tracking, not language) | **no**: the checker is itself an LLM returning JSON `feedback` | state-vs-intent consistency only; no conflict classes | reference-type enum only; no versioning/commit | simulated distributed controller with ISS guarantees | 2 case studies, qualitative; no numeric results or baselines |
| ReacTOD | task-oriented dialogue (not UAV) | LLM tool calls in a bounded ReAct loop | yes: persistent multi-domain belief table | coreference *consistency check* that triggers history retrieval | **yes**: deterministic validator gates every state change (action compliance, schema conformance, coreference consistency) | not stated for contradictory user instructions; revisions overwrite slot values | typed slots; upsert-only, deletion via a null value; versioning/rollback not stated | none | MultiWOZ 2.1 + SGD zero-shot JGA; 93.1% self-correction of intercepted errors |
| NeLV (position) | UAV missions | LLM parser → route/path planners | not stated | not stated | not stated | not stated | not stated | described across 5 components | 3 use-case demonstrations |
| XR-Uhura | model-based plans (not UAV) | LLM + automated planners | interactive repair loop | not stated | formal verification by planners | conflicts detected and verbalised for the user | not stated | none | not stated (abstract only) |
| MultiTurnInstruct | instruction following | — (benchmark) | yes, by construction | — | — | conflicting instructions as a task category | — | — | ~1.1K human-in-the-loop conversations |
| Turnback DST / MultiWOZ 2.1 | dialogue state tracking | — (benchmarks) | yes | slot-level | — | user changes of mind (turnback) | dialogue state, no transactions | — | JGA |

## The gap, stated precisely
Each dimension this work combines already exists somewhere:
- deterministic validation of LLM output that gates state writes exists in **ReacTOD** (dialogue, not UAV, and for schema/action/coreference consistency rather than domain conflicts);
- deterministic checking of LLM output in a **UAV** setting exists in **PEACE** (geometric limits on motion commands) and in **Ping et al.** (solver feasibility of a specification);
- multi-turn revision of a stored intent in a UAV setting exists in **UAVGENT**, but its checker is another LLM;
- conflicting and revised instructions as an evaluation target exist in **MultiTurnInstruct** and **Turnback DST**, outside robotics.

What the full-text review did **not** find stated in any single work: a **typed, versioned mission state
for UAV missions with transactional commit-or-reject semantics, instruction-versus-mission conflict
detection over an explicit conflict taxonomy, and deterministic (non-LLM) validation, evaluated per
turn with a safety-oriented unsafe-commit metric.** This is the combination claimed, and it is stated
as a combination, not as a new mechanism.

**Limits of this claim.** Nine works were read (four in full). The search was three targeted web
searches plus citation following, not a systematic review over IEEE Xplore, ACM DL, Scopus or
Google Scholar with a recorded query protocol. Absence of a statement in these nine works is weak
evidence about the literature as a whole, so the manuscript claims a combination and an evaluation
protocol, **not** a novel mechanism, and does not assert that no prior system has done this.

## Closest prior work and how this differs (conservative)
- **Ping et al. (highest overlap on division of labour).** Their LLM chooses a *repair mode* (predicate vs temporal relaxation), i.e. it makes a semantic decision about the specification; here the model never chooses what is acceptable — it only produces a reading, and acceptability is decided by rules it cannot influence. Their conflicts are intra-specification infeasibility; ours are between a new instruction and existing mission content. Theirs is single-turn.
- **PEACE (overlap on typed plan + validation).** Single-pass planning with no state revision, geometric checks on motion commands only, no conflict taxonomy, no state versioning. It does integrate with a real autopilot stack, which this work deliberately does not.
- **UAVGENT (overlap on mid-mission revision).** Its verification step is an LLM, so an interpretation error and a validation error are correlated; the whole point of the present design is that they cannot be.
- **ReacTOD (overlap on symbolic validation gating writes).** Closest in architecture, in a different domain, with slot-level state and no transactional versioning; it reports a self-correction rate rather than a commit-safety rate.

## Record re-check (2026-11-26)
Title, ordered authors and year of all nine works were re-checked against arXiv, ACL Anthology and MIT
DSpace: no discrepancy. The DSpace record does not state the degree level of the XR-Uhura thesis, so the
bibliography now says "Thesis". arXiv comment fields state EMNLP 2025 Findings (MultiTurnInstruct) and
"SereTOD Workshop at EMNLP 2022" (Turnback utterances); the paper cites both as arXiv records. This
re-check covered bibliographic fields, not the paper's descriptions of each work's content.

## Conference-version update (2026-11-26)
- **ReacTOD re-read in full (arXiv 2605.19077v1).** Correction: 93.1 % is the share of *turns* that triggered a
  validator correction and recovered (636/683, Qwen3-8B, MultiWOZ 2.1), not a share of intercepted errors.
  It is treated as the base (closest reference) paper; no code reuse and no experimental comparison.
- **Added, abstract-level only (records checked on arXiv):** 2309.09919, 2410.14865, 2603.21523,
  2601.03281, 2606.31073, 2312.14950. Found by three web searches; not a systematic review.

## Verification appendix (2026-11-28)
Two works cited by the manuscript but absent from the coverage table above were fetched and checked
in this phase, because an external manuscript candidate added specific factual claims about them.

| Work | Coverage (manuscript Table II reads "Selected sections") | Record checked against |
|---|---|---|
| MultiUAV-Plat (Zhang et al. 2026) | selected sections: abstract, introduction, related work and the platform section of the HTML text — about half the body. **Experimental sections not read.** | arXiv 2606.31073v1 |
| α³-Bench (Ferrag et al. 2026) | selected sections: abstract and introduction of the HTML text — about a quarter of the body. **Experimental sections not read.** | arXiv 2601.03281v1 |

Verified from the text: MultiUAV-Plat's "75 mission sessions, 1500 natural-language tasks, and 9396
validation checks", its six model entities (Drone, Target, Obstacle, Environment, Session, Task),
its create/update/query/delete control layer with task-allocation conflict checks, and its
per-agent session context for multi-turn planning. For α³-Bench: the "language-mediated control
loop between an LLM-based UAV agent and a human operator", its six evaluation pillars, and its
corpus of 113k conversational UAV episodes.

Both are close prior work in the UAV-agent setting and both already provide stateful multi-UAV
interaction, so no AERIS claim may rest on their absence. This re-check covered the sections listed
above only; it remains targeted, not systematic.

## Coverage agrees with the manuscript (checked 2026-11-29)

The manuscript's Table II and this document now record the same coverage for every cited work:
four at full text (ReacTOD, PEACE, Ping et al., UAVGENT), two at "Selected sections"
(MultiUAV-Plat, α³-Bench) and two at abstract level (XR-Uhura, and the dialogue benchmarks). The
manuscript carries a sentence naming which sections were inspected for the two added works and
stating that their experimental sections were not reviewed.

Neither work may be described as comprehensively reviewed, and no claim in the paper rests on their
absence of a feature. The search remains targeted, not systematic: there is no recorded query
protocol over IEEE Xplore, the ACM Digital Library, Scopus or Google Scholar, so absence of a
statement in these eleven works is weak evidence about the literature as a whole.

The defensible contribution is therefore a **combination**, evaluated: a typed and versioned
symbolic mission state; transactional commit-or-reject semantics; deterministic reference
resolution; validation of a new instruction against existing mission content under an explicit
conflict taxonomy; and per-turn evaluation including an unsafe-commit analysis. Persistent state,
multi-turn UAV dialogue, mission planning and validation of model output each already exist in
prior work, as the comparison above records. This is not a priority or absolute novelty claim.
