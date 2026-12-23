# Spec-driven apps

An app is built spec first when its `.claude/README.md` lists `prds/`, `tdrs/`, `engineering/` and `tasks/`. Start
one, or move an existing app to it, with the `spec-setup` skill. The app's own copy of the rules (its READMEs) is
what applies; this page is the method they come from.

## The folders, in the order of work

```
prds/          what the business wants: one decision per file (<PFX>-P001), rules, acceptance criteria
prds/open-questions/   what is not decided (<PFX>-Q001), each with an assumed answer, walked one by one
tdrs/          how it is built, only when hard to roll back and not settled by Frappe or frappe-claude (<PFX>-T001)
engineering/   the target architecture and the data model (ERD), drawn from confirmed decisions only
tasks/         the work queue (<PFX>-S001), one problem each: skills plan-task → groom-task → implement-task
```

## Scopes: the app and its modules

The app's specs are one scope, in `.claude/`. A module whose decisions would crowd the app's gets a scope of its own
beside it, in a folder named as its code folder (`<app>/<module_folder>/`), with the same four folders:

```
.claude/
├── README.md              the app: method version, the scopes table, shared terms, the docs rule
├── prds/ tdrs/ engineering/ tasks/      the app's scope: what spans modules (shared roles, naming, the build),
│                                        the architecture, and the data model's overview of how modules connect
└── <module_folder>/       one per module with a scope of its own
    ├── README.md
    └── prds/ tdrs/ engineering/ tasks/  the module's decisions, its ERD, its tasks
```

1. **The scopes table** in `.claude/README.md` lists every module in `<app>/modules.txt` with its folder and prefix, or
   "the app's scope" when its decisions stay with the app.
2. **A spec belongs to one scope:** the module whose DocTypes and rules it decides; a decision spanning modules is the
   app's. Other scopes link to it, never copy it.
3. **A task belongs to one scope.** Work across modules is one task per scope, the later depending on the earlier.
4. **Each scope keeps its own open questions** (rule 3).
5. A small app keeps one scope; a module gets its own when its specs grow (the `spec-setup` skill, `add-module`).
   Specs already written move into it with their IDs unchanged. An app whose specs were never split by module, or
   were split by hand, moves to scopes in one pass (`spec-setup`, `restructure`).

## Spec IDs

Every PRD, question, TDR and task has an ID `<PFX>-<kind><nnn>`: kind `P`, `Q`, `T` or `S`, three digits
(`FLT-P001`, `FLT-S012`).

1. **One prefix per scope:** three capital letters, listed in the scopes table, unique in the app, and never the start
   of one of the app's naming series or `autoname` formats (`TRP-.YYYY.-` rules out `TRP`), so an ID never reads as a
   record's name.
2. **Each prefix counts its own numbers;** each index keeps its next free one.
3. **The whole ID is written everywhere:** file names (`FLT-P001-<short-name>.md`), indexes, other specs, code
   comments, commit messages. No short form, not even inside its own scope: a short one in code or a commit cannot say
   which scope it means.
4. **An ID is permanent:** never renumbered, never given another prefix, kept when its spec moves to another scope; a
   dropped ID is never reused.
5. **Specs numbered before prefixes** (`P028`) gain, once, the prefix of the scope they are filed in, their number
   unchanged (`FLT-P028`), when the app moves to this method: filed first, then prefixed, so none keeps the app's
   prefix inside a module. Searching the old number still finds them, in old commits too.

## Rules

1. **Nothing assumed is a decision.** Claude writes a PRD or TDR as **Assumed**; only the owner makes it
   **Confirmed**.
2. **A spec is open until built on.** While no Done task serves a PRD or TDR, planning is still a discussion: a
   changed decision is edited in place and one no longer wanted is dropped, never superseded, so the specs stay clean;
   its Date shows the latest owner decision. Once a Done task serves it, it is locked: a change gets a new file that
   **Supersedes** it and lists the Done tasks to rework, and the old one is marked **Superseded by** it. A Ready or In
   Progress task whose PRD or TDR changes goes back to the `groom-task` skill. IDs are permanent (Spec IDs above).
3. **Questions are asked one at a time**, each with Claude's recommendation, and recorded in one shared list per
   scope: one file per topic, never a question in another topic's file.
4. **A PRD holds the business, never the technique**; a TDR never decides the business.
5. **The ERD and the tasks wait** until the PRDs and TDRs they rest on are settled.
6. **Readiness gate.** A task is built only when its questions are closed, the tasks it depends on are Done, its PRDs
   and TDRs are Confirmed, those PRDs' acceptance criteria are confirmed, and any UI it builds has an approved mockup.
7. **Each acceptance criterion becomes a test, and Done means CI is green.** A task is Done only once its commit is
   pushed and CI passes on it (a fresh site, [testing.md](testing.md)); until then it stays In Progress. The task
   records that run, its id and commit, and the `spec-setup` skill's `check` reports any Done task without one. While
   CI on the default branch is red, fixing it comes before any new task.
8. **`docs/` is the owner's to start** ([docs.md](docs.md)): the specs hold the decisions and the code what is built,
   before and after release. No task writes `docs/` or waits for it. When the owner wants, `/app-docs <app>` writes it
   from both, each page naming the PRDs and TDRs it comes from, and `/app-docs <app> update` follows later changes.
9. **No server addresses, passwords or tokens** in any spec.

## Versions of the method

The templates in `skills/spec-setup/templates/` carry a version line (`spec-driven <date>`, with `.2`, `.3` for a
later change the same day). When the method changes, the version changes, and the `spec-setup` skill's `check`
shows an app where its copy differs.
