# `<app>`: specs

`<app>` is built spec first (<method>; frappe-claude `rules/spec-driven.md`). Every decision is written here before
any code, one file each, and walked through with the owner one by one. The project's own rules (its apps, languages,
glossary) are in the project's `.claude/`, not here.

| Folder | Holds | Read it to |
|---|---|---|
| [prds/](prds/README.md) | Business decisions (`<PFX>-P001`): rules and acceptance criteria | Know **what** the app must do |
| [prds/open-questions/](prds/open-questions/README.md) | What is not decided yet (`<PFX>-Q001`), with an assumed answer | Know what to ask the owner next |
| [tdrs/](tdrs/README.md) | Technical decisions hard to roll back (`<PFX>-T001`) | Know **how** it is built, and why |
| [engineering/](engineering/README.md) | The target architecture and the data model | See the whole app, built and planned |
| [tasks/](tasks/README.md) | The work queue (`<PFX>-S001`), one problem each, with the readiness gate | Know what to build next, and whether it can start |

Order of work: PRD → TDR (when the test in [tdrs/](tdrs/README.md) applies) → engineering → task (the `plan-task`
skill, `groom-task` if it waited) → code and tests (the `implement-task` skill), each task only once it passes the
readiness gate in [tasks/](tasks/README.md).

## Scopes and IDs

Every module of `<app>/modules.txt`, and the scope its decisions belong to. The folders above are the app's scope:
what spans modules, and every module without a scope of its own. A module gets one when its specs grow; its folder
is named as its code folder.

| Module | Scope | Folder | Prefix |
|---|---|---|---|
| `<Module>` | the app's | `.` | `<PFX>` |

An ID is `<prefix>-<kind><nnn>` (`<PFX>-P001`), written whole everywhere: file names, indexes, other specs, code
comments and commits. Each prefix counts its own numbers; an ID is never renumbered, never re-prefixed, and kept
when its spec moves to another scope (`rules/spec-driven.md`, Spec IDs). A prefix is three capital letters, never
the start of one of `<app>`'s naming series.

A spec belongs to one scope, the module whose DocTypes and rules it decides; others link to it. A task belongs to one
scope: work across modules is one task per scope, the later depending on the earlier.

## `docs/` during development

This overrides frappe-claude's "docs ship with the change" for `<app>` (owner, <date>):

1. Until the app is ready for production, decisions are written here only. `../docs/` is frozen and not updated.
   What is built is the code and its tests.
2. A PRD's or TDR's "Already in place" names the code (`file: function`, the DocType folder), never `docs/`.
3. At release, `docs/` is written from these specs and the code (the `app-docs` skill), each page naming the PRDs
   and TDRs it comes from ("Rules: <PFX>-P005, <PFX>-P012").
4. After release, a change starts with a PRD or TDR, then the code, then the `docs/` lines it touches, in one change.
   A superseded PRD or TDR is searched for in `docs/` and each line that cites it is updated or dropped.
