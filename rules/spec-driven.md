# Spec-driven apps

An app is built spec first when its `.claude/README.md` lists `prds/`, `tdrs/`, `engineering/` and `tasks/`. Start
one, or move an existing app to it, with `/spec-setup`. The app's own copy of the rules (its READMEs) is what applies;
this page is the method they come from.

## The folders, in the order of work

```
prds/          what the business wants: one decision per file (P0xx), rules, acceptance criteria
prds/open-questions/   what is not decided (Q0xx), each with an assumed answer, walked one by one
tdrs/          how it is built, only when hard to roll back and not settled by Frappe or frappe-claude (T0xx)
engineering/   the target architecture and the data model (ERD), drawn from confirmed decisions only
tasks/         the work queue (S0xx), one problem each: /plan-task → /groom-task → /implement-task
```

## Rules

1. **Nothing assumed is a decision.** Claude writes a PRD or TDR as **Assumed**; only the owner makes it
   **Confirmed**. A changed decision gets a new file and the old one is **Superseded by** it.
2. **Questions are asked one at a time**, each with Claude's recommendation, and recorded in one shared list.
3. **A PRD holds the business, never the technique**; a TDR never decides the business.
4. **The ERD and the tasks wait** until the PRDs and TDRs they rest on are settled.
5. **Readiness gate.** A task is built only when its questions are closed, the tasks it depends on are Done, its PRDs
   and TDRs are Confirmed, those PRDs' acceptance criteria are confirmed, and any UI it builds has an approved mockup.
6. **Each acceptance criterion becomes a test.**
7. **`docs/` is frozen during development** (an exception to [docs.md](docs.md)): the specs hold the decisions and the
   code what is built. At release `docs/` is written from both (`/app-docs`), each page naming the PRDs and TDRs it
   comes from; after release a change updates its spec, the code and `docs/` together.
8. **No server addresses, passwords or tokens** in any spec.

## Versions of the method

The templates in `skills/spec-setup/templates/` carry a version line (`spec-driven <date>`). When the method
changes, the date changes, and `/spec-setup check` shows an app where its copy differs.
