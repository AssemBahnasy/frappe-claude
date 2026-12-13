# Spec-driven apps

An app is built spec first when its `.claude/README.md` lists `prds/`, `tdrs/`, `engineering/` and `tasks/`. Start
one, or move an existing app to it, with the `spec-setup` skill. The app's own copy of the rules (its READMEs) is
what applies; this page is the method they come from.

## The folders, in the order of work

```
prds/          what the business wants: one decision per file (P0xx), rules, acceptance criteria
prds/open-questions/   what is not decided (Q0xx), each with an assumed answer, walked one by one
tdrs/          how it is built, only when hard to roll back and not settled by Frappe or frappe-claude (T0xx)
engineering/   the target architecture and the data model (ERD), drawn from confirmed decisions only
tasks/         the work queue (S0xx), one problem each: skills plan-task → groom-task → implement-task
```

## Rules

1. **Nothing assumed is a decision.** Claude writes a PRD or TDR as **Assumed**; only the owner makes it
   **Confirmed**.
2. **A spec is open until built on.** While no Done task serves a PRD or TDR, planning is still a discussion: a
   changed decision is edited in place and one no longer wanted is dropped, never superseded, so the specs stay clean;
   its Date shows the latest owner decision. Once a Done task serves it, it is locked: a change gets a new file that
   **Supersedes** it and lists the Done tasks to rework, and the old one is marked **Superseded by** it. A Ready or In
   Progress task whose PRD or TDR changes goes back to the `groom-task` skill. A dropped number is never reused, and
   nothing is renumbered once any task exists.
3. **Questions are asked one at a time**, each with Claude's recommendation, and recorded in one shared list: one
   file per topic, never a question in another topic's file.
4. **A PRD holds the business, never the technique**; a TDR never decides the business.
5. **The ERD and the tasks wait** until the PRDs and TDRs they rest on are settled.
6. **Readiness gate.** A task is built only when its questions are closed, the tasks it depends on are Done, its PRDs
   and TDRs are Confirmed, those PRDs' acceptance criteria are confirmed, and any UI it builds has an approved mockup.
7. **Each acceptance criterion becomes a test, and Done means CI is green.** A task is Done only once its commit is
   pushed and CI passes on it (a fresh site, [testing.md](testing.md)); until then it stays In Progress. While CI on
   the default branch is red, fixing it comes before any new task.
8. **`docs/` is frozen during development** (an exception to [docs.md](docs.md)): the specs hold the decisions and the
   code what is built. At release `docs/` is written from both (the `app-docs` skill), each page naming the PRDs and
   TDRs it comes from; after release a change updates its spec, the code and `docs/` together.
9. **No server addresses, passwords or tokens** in any spec.

## Versions of the method

The templates in `skills/spec-setup/templates/` carry a version line (`spec-driven <date>`). When the method
changes, the date changes, and the `spec-setup` skill's `check` shows an app where its copy differs.
