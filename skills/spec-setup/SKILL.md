---
name: spec-setup
description: Set up spec-driven development in a Frappe app's `.claude/` folder - PRDs, open questions, TDRs, engineering and tasks - from frappe-claude's templates; or move an existing app to it; or check an app's copy against the current method. Use when the user says "set up specs", "spec-driven", "/spec-setup <app>", "start PRDs for this app", or starts a new app that should be built spec first.
argument-hint: "<app> [new | adopt | check]"
---

# Set up spec-driven development

The method is [../../rules/spec-driven.md](../../rules/spec-driven.md). The templates are in
[templates/claude/](templates/README.md), laid out exactly as they land in `<bench>/apps/<app>/.claude/`. They are copied,
not linked, so the specs travel with the app's repo and read the same to anyone without frappe-claude.

## Rules

1. Never overwrite or delete a file in the app without the owner's yes; show what would change first.
2. Replace every placeholder: `<app>` (the app's name), `<date>` (today), `<method>` (the version line in
   `templates/README.md`). Leave the indexes empty: no PRD, question, TDR or task is invented.
3. A project's own facts (its suite, apps, languages, glossary) stay in the project's rules; the app's
   `.claude/README.md` links to them, never copies them.
4. Leave everything uncommitted unless the owner asks.

## new: a new app

1. Check `<bench>/apps/<app>/.claude/` does not hold these folders yet; if it does, use `check`.
2. Copy `templates/claude/` into `.claude/`, filling the placeholders.
3. Add one line to `docs/README.md`, if the app has one: frozen during development, specs in `../.claude/`.
4. Report the tree created, then ask the owner to describe the business in their own words: the first PRDs are
   written from that, every one Assumed, every assumption an open question.

## adopt: an existing app

1. Read what the app already has: its `.claude/` plans and decisions, its `docs/`, its code.
2. Run `new` for the missing folders.
3. Turn each decision found into an Assumed PRD (or TDR when it passes the test in `tdrs/README.md`), naming where it
   came from, and each gap or undecided point into an open question. "Already in place" names the code.
4. Walk the questions with the owner one by one. Remove old plan files only once the owner confirms that everything
   in them is now in a PRD, TDR or question (git history keeps them).

## check: an app already set up

1. Compare each README and template in the app's `.claude/` with `templates/claude/`, and the app's method version with
   `templates/README.md`.
2. Report each difference: a newer method rule, or the app's own deliberate change (keep that).
3. Update only what the owner approves; update the app's method version line.
