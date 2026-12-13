---
name: plan-task
description: Plan one task of a spec-driven Frappe app (one whose `.claude/README.md` lists prds/, tdrs/ and tasks/) - read the specs and the code, ask instead of assuming, and write its scope's `tasks/<PFX>-S0xx-<name>.md` with its index row. Never writes code. Use when the user says "plan a task", "/plan-task <feature> [scope]", "split the work into tasks", or "what is the next task".
argument-hint: "<app> <feature or problem> [scope, e.g. server only, without UI]"
---

# Plan a task

The app's specs are in `<bench>/apps/<app>/.claude/`: read its `README.md` first; it names the folders, the order of
work, the scopes table (each module with its prefix and folder) and any rule that overrides frappe-claude's (such as
`docs/` frozen during development). A module with a scope of its own keeps its specs in `.claude/<module_folder>/`;
the others are in the app's scope, `.claude/`. The task template and the readiness gate are in each scope's
`tasks/README.md` and `tasks/_template.md`.

## Rules

1. **No code.** Planning writes only spec files.
2. **Zero assumptions.** A business rule, a field, an error's behaviour, a permission or the scope is asked, never
   chosen: use AskUserQuestion, the recommended option first. Each answer is recorded in the shared question list
   (`.claude/prds/open-questions/`), closed into its PRD by the PRD rules.
3. **Read first:** the app's `.claude/README.md`, the PRDs and TDRs the task serves, `engineering/architecture.md` and
   `engineering/data-model/` (the overview and the files of the modules the task touches), and the code the task
   will touch.
4. **Only confirmed decisions.** A task that rests on an Assumed PRD or TDR, or on a PRD whose acceptance criteria are
   not confirmed, is Blocked, and says why.
5. **One problem per task.** A task that would need more than one review is split, each part its own task, with
   Depends on between them.
6. **Duplicate guard.** Search every scope's `tasks/` for the same PRD, rule or files. If a similar task exists or
   was done, ask what is different before planning.
7. **No stale spec.** If the task needs a decision to change, stop and propose the change. Only on the owner's yes,
   change the PRD or TDR (in place while no Done task serves it, else a new one that supersedes it:
   `rules/spec-driven.md` rule 2) and update `engineering/` where it changes.
8. **Data model first.** A new or changed DocType or link is proposed as a fields table and approved before the task
   is written; the module's file in `engineering/data-model/` is updated once approved (the `new-doctype` skill
   explains the proposal).
9. **UI needs a mockup.** A task that builds a screen links its approved mockup, or stays Blocked on it.
10. **Scope and ID.** The task belongs to the scope of the module it changes; work across modules is one task per
    scope, the later depending on the earlier. Its ID is the next free one in that scope's `tasks/README.md`
    (`<PFX>-S0xx`), written whole; then its index row, and the next free number moved on.

## Steps

1. Read the request. If the scope is unclear, ask it (for example: server only, or with its form?).
2. Read the specs and the code (rule 3), and look up how Frappe does what the task needs (invoke the
   `frappe-source` skill).
3. Run the duplicate guard (rule 6).
4. List what is not decided. Ask the questions one by one, each with a recommendation.
5. Write the task from `_template.md`: What, Why (the PRD rules it carries out), How (bottom-up, only the layers it
   touches, each naming its file and function), the acceptance criteria cited from the PRD plus technical checks,
   Blockers, open question IDs.
6. Set its status by the readiness gate, add its index row, move the next free number.
7. Report: the task, any question still open, its status, and what it depends on.
