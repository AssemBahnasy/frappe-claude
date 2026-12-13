---
name: groom-task
description: Review a planned task of a spec-driven Frappe app before it is built - check it against the code, the PRDs and TDRs it serves and the other tasks, list the drift, ask instead of assuming, then rewrite the task and its status. Never writes code. Use when the user says "/groom-task S007", "review this task", "is this task still right", or before building a task planned a while ago or out of order.
argument-hint: "<app> <PFX-S0xx>"
---

# Groom a task

A task planned days ago may no longer match the code or the decisions. Grooming finds the drift and rewrites the
task before anyone builds it. The app's rules are in `<bench>/apps/<app>/.claude/README.md`; its scopes table
gives the folder of the task's prefix (`.claude/` for the app's scope, `.claude/<module_folder>/` for a module's),
where `tasks/` holds the template and the readiness gate.

## Rules

1. **No code.**
2. **Zero assumptions.** Each drift that needs a choice is asked (AskUserQuestion, the recommended option first) and
   recorded in the shared question list.
3. **No decision changes without the owner.** On the owner's yes, a PRD or TDR that must change is edited in place
   while no Done task serves it, else gets a new one that supersedes it (`rules/spec-driven.md` rule 2).
4. **One problem per task.** If the task has grown, split it.

## Steps

1. Read the task, then each PRD and TDR it serves. Has any been superseded, dropped, or edited in its rules or
   acceptance criteria, since the task was written?
2. Read the code the task touches now. Have its files or functions moved or been renamed? Has another task already
   built part of it?
3. Check each task it depends on: still planned, Done, or dropped?
4. List the drift in three kinds:
   - task against code;
   - task against PRD or TDR;
   - task against other tasks.
5. Ask the questions the drift raises, one by one.
6. Rewrite the task (How, acceptance criteria, Depends on, Blockers, open questions), set its status by the readiness
   gate, and update its index row.
7. Report the drift found and what changed in the task.
