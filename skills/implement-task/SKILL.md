---
name: implement-task
description: Build one Ready task of a spec-driven Frappe app - check the readiness gate, audit the code, build bottom-up the Frappe way, verify on the bench, check every acceptance criterion, stop for review, and mark it Done once CI passes on its pushed commit. Use when the user says "/implement-task S001", "build S001", "implement the next task".
argument-hint: "<app> <PFX-S0xx>"
---

# Implement a task

The app's rules are in `<bench>/apps/<app>/.claude/README.md` (read it first: it may override frappe-claude's, such
as `docs/` frozen during development). The task is `tasks/<PFX>-S0xx-<name>.md` in the folder its prefix names
in the scopes table (`.claude/`, or `.claude/<module_folder>/`); the readiness gate is in that `tasks/README.md`.
Commits and code comments cite the task by its full ID.

## Rules

1. **Start only when the gate passes** and CI on the default branch is green (`gh run list -L 3`). Otherwise list
   what is missing (open questions, tasks not Done, an Assumed PRD or TDR, criteria not confirmed, a mockup not
   approved, a red CI run with its failing tests) and stop.
2. **Build only what the task says.** Anything unexpected mid-way (a rule the specs do not cover, code that differs
   from the task, a Frappe limit) stops the build: ask ("I found X; carry on this way?", AskUserQuestion) and record
   the answer in the shared question list.
3. **Frappe's way.** Look up how Frappe does it now (invoke the `frappe-source` skill), then invoke the skill each step
   needs: `new-doctype`, `new-endpoint`, `new-report`, `seed-data`, `new-patch`, `translations`, `frappe-vue`.
   frappe-claude's rules apply: layers, translations, permissions on the server, global names.
4. **Tests ship with the change**, one at least for each acceptance criterion.
5. **Specs, not docs, during development.** Update `.claude/engineering/` (the package from Planned to Built, the data
   model); update `docs/` only if the app's README says it is no longer frozen.
6. **No commit** unless the owner asks. Stop for review when Done.

## Steps

1. **Load** the task, the PRDs and TDRs it serves, `engineering/architecture.md` and the
   files of `engineering/data-model/` for the modules it touches.
2. **Gate.** Check the readiness gate (rule 1).
3. **Audit** the code the task touches. If it has drifted from the task, stop and suggest the `groom-task` skill.
4. **Mark In Progress** in the task and its index row.
5. **Build bottom-up**, following How: DocType → controller → feature function → endpoint → form script or page →
   tests → translations.
6. **Verify** with the `bench-verify` skill: migrate and build, `ruff` and `pre-commit` on the changed files, the tests
   on the project's test site, and for UI the browser in light and dark mode and each language the project ships.
7. **Check each acceptance criterion** with its evidence: the test that proves it, or the browser check. A criterion
   not met keeps the task In Progress.
8. **Report and stop for review:** update `engineering/`, and report what was built, each criterion with its
   evidence and the verify output. A failed step is reported with its output, never called passed. The task stays
   In Progress.
9. **Done after CI.** Once the owner has the code committed and pushed, watch its CI run (the `bench-verify` skill,
   step 5). Green: fill the task's CI line ("CI green on its pushed commit: run <id> on `<commit>` (<date>)"), then
   mark Done in the task and its index row. Red: fix it first; the task stays In Progress.
