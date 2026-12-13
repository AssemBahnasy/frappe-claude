# Tasks

The work queue of `<scope>`: one problem per task (`<PFX>-S0xx`, a step), planned from confirmed PRDs and TDRs
with the `plan-task` skill, reviewed with the `groom-task` skill when it has waited, built with the `implement-task`
skill. No task is planned before the PRDs and TDRs it serves are settled.

| Task | Name | Status | Depends on | Serves |
|---|---|---|---|---|

Next free number: <PFX>-S001.

## Statuses

| Status | Means |
|---|---|
| To Do | Planned |
| Ready | Passes the readiness gate |
| In Progress | Being built |
| Done | Every acceptance criterion met and checked, and CI green on its pushed commit |
| Blocked | A question, a task it depends on, or a mockup is still open |

## Readiness gate

A task is Ready only when all five hold:

1. None of its open questions is open.
2. Every task it depends on is Done.
3. Every PRD and TDR it serves is Confirmed.
4. Those PRDs' acceptance criteria are confirmed.
5. Any UI it builds has an approved mockup.

## Rules

- An ID is written whole everywhere (code comments and commits too), never renumbered or re-prefixed; a dropped one is
  never reused (`rules/spec-driven.md`, Spec IDs). The template is [_template.md](_template.md).
- A task belongs to this scope only. Work that also touches another module's scope is one task there too, the later
  depending on the earlier by its full ID; a spec of another scope is cited by its full ID and linked.
- A task cites its PRD's acceptance criteria and adds only technical checks; it never copies them.
- A task never changes a decision: a change goes to the owner, then to the PRD or TDR (edited in place while no Done
  task serves it, else a new one that supersedes it: `rules/spec-driven.md` rule 2).
- A Ready or In Progress task whose PRD or TDR changes goes back to the `groom-task` skill before it is built on.
- Done means built, verified (the `bench-verify` skill), `../engineering/` updated, reviewed by the owner, pushed, and
  CI green on that commit (a fresh site; the test site can hide what one shows). Until then the task stays In
  Progress. The task's last acceptance criterion records the run: its id and commit. Nothing is committed unless the
  owner asks.
- While CI on the default branch is red, fixing it comes before any new task.
