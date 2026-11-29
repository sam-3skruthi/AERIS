# ADR-0003 — Flatten scaffold into repository root

- **Status:** Accepted
- **Date:** 2026-09-20

## Context

The initial scaffold was delivered nested as
`drone/drone-project-claude-workspace/drone_project_scaffold/…`, while all
project instructions and specs treat `drone/` as the repository root
(`drone/CLAUDE.md`, `drone/nlp/spec/`). The wrapper directories contained
nothing else (0 code files; documentation and empty placeholder dirs only).

## Decision

Move the scaffold contents to `drone/` and remove the two empty wrapper
directories. Initialise a git repository at `drone/` (no commits made
automatically).

## Consequences

- Paths in all documentation now resolve as written.
- `PROJECT_ROADMAP.md` renamed to `PROJECT_PHASE_ROADMAP.md` to match the
  project brief.
