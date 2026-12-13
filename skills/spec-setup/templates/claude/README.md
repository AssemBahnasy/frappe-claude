# `<app>`: specs

`<app>` is built spec first (<method>; frappe-claude `rules/spec-driven.md`). Every decision is written here before
any code, one file each, and walked through with the owner one by one. The project's own rules (its apps, languages,
glossary) are in the project's `.claude/`, not here.

| Folder | Holds | Read it to |
|---|---|---|
| [prds/](prds/README.md) | Business decisions (`P0xx`): rules and acceptance criteria | Know **what** the app must do |
| [prds/open-questions/](prds/open-questions/README.md) | What is not decided yet (`Q0xx`), with an assumed answer | Know what to ask the owner next |
| [tdrs/](tdrs/README.md) | Technical decisions hard to roll back (`T0xx`) | Know **how** it is built, and why |
| [engineering/](engineering/README.md) | The target architecture and the data model | See the whole app, built and planned |
| [tasks/](tasks/README.md) | The work queue (`S0xx`), one problem each, with the readiness gate | Know what to build next, and whether it can start |

Order of work: PRD → TDR (when the test in [tdrs/](tdrs/README.md) applies) → engineering → task (the `plan-task`
skill, `groom-task` if it waited) → code and tests (the `implement-task` skill), each task only once it passes the
readiness gate in [tasks/](tasks/README.md).

## `docs/` during development

This overrides frappe-claude's "docs ship with the change" for `<app>` (owner, <date>):

1. Until the app is ready for production, decisions are written here only. `../docs/` is frozen and not updated.
   What is built is the code and its tests.
2. A PRD's or TDR's "Already in place" names the code (`file: function`, the DocType folder), never `docs/`.
3. At release, `docs/` is written from these specs and the code (the `app-docs` skill), each page naming the PRDs
   and TDRs it comes from ("Rules: P005, P012").
4. After release, a change starts with a PRD or TDR, then the code, then the `docs/` lines it touches, in one change.
   A superseded PRD or TDR is searched for in `docs/` and each line that cites it is updated or dropped.
