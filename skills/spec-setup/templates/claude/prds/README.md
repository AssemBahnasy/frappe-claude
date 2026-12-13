# PRDs

The business decisions behind `<scope>`: what it must do and why. **One file, one decision.** How each is built:
[../tdrs/](../tdrs/README.md); what is built is the code itself (`docs/` is frozen until release:
[../README.md](../README.md)).

| PRD | Decision | Status |
|---|---|---|

[open-questions/](open-questions/README.md): what is not decided yet.

## Adding a PRD

1. Copy [_template.md](_template.md) to `<PFX>-P<next number>-<short-name>.md`, three digits.
2. Add its row above and move the next free number on.
3. Put anything assumed in [open-questions/](open-questions/README.md), never in a Confirmed PRD.

Next free number: <PFX>-P001.

## Rules

- An ID is written whole everywhere, never renumbered or re-prefixed; a dropped one is never reused
  (`rules/spec-driven.md`, Spec IDs).
- A PRD records only what the owner decided, never a technique. Facts about the code or outside systems name their
  source.
- Statuses: **Assumed** (written by Claude, waiting for the owner), **Confirmed** (by the owner), **Superseded by
  <PFX>-P0xx**.
- Sections: Decision (one sentence), Why, Rules (numbered), Acceptance criteria, Already in place, Open questions
  ([_template.md](_template.md)). A Confirmed PRD holds no assumption: it goes to open questions.
- A PRD is built only when it is Confirmed **and** its acceptance criteria are confirmed; each criterion becomes a
  test.
- A PRD is open while no Done task serves it: a changed decision is edited in place, one no longer wanted is dropped,
  and its Date shows the latest owner decision. Once a Done task serves it, a change gets a new PRD that supersedes it
  and lists the Done tasks to rework; the old one is marked Superseded and kept (`rules/spec-driven.md` rule 2).
- Closing a question adds its answer to the PRD it clarifies, or makes a new PRD when it is a decision of its own.
- No server addresses, passwords or tokens in any PRD.
