# TDRs

The technical decisions behind `<scope>` that are hard to roll back: how a confirmed business decision
([../prds/](../prds/README.md)) is built, and why this way. **One file, one decision.**

| TDR | Decision | Serves | Status |
|---|---|---|---|

## Is it a TDR?

Only if both are true:

1. Changing it later means migrating data or rewriting an integration.
2. Neither Frappe nor frappe-claude's rules already decide it (the framework, database, ORM, authentication,
   permissions, UI library, tests, translations and code layout are decided there, and are not repeated here).

## Adding a TDR

1. Copy [_template.md](_template.md) to `<PFX>-T<next number>-<short-name>.md`, three digits.
2. Add its row above and move the next free number on.
3. Put anything not decided in the [open questions](../prds/open-questions/README.md), never in the TDR.

Next free number: <PFX>-T001.

## Rules

- An ID is written whole everywhere, never renumbered or re-prefixed; a dropped one is never reused
  (`rules/spec-driven.md`, Spec IDs).
- A TDR serves at least one PRD and never decides business: a business choice found while designing goes back as a
  question on the PRD.
- Statuses: **Assumed** (written by Claude, waiting for the owner), **Confirmed** (by the owner), **Superseded by
  <PFX>-T0xx**. A TDR is open while no Done task serves it: a changed decision is edited in place, one no longer
  wanted is dropped. Once a Done task serves it, a change gets a new TDR that supersedes it; the old one is kept
  (`rules/spec-driven.md` rule 2).
- Why rests on evidence, with sources and versions (the `frappe-source` skill), or a test run on the bench.
- A TDR is built only when it is Confirmed and the PRDs it serves have confirmed acceptance criteria.
- After it is built, `docs/` says what the code does; the TDR keeps why and is not edited to follow the code.
- No server addresses, passwords or tokens in any TDR.
