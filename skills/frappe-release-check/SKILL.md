---
name: frappe-release-check
description: Compare frappe-claude's rules and skills with what Frappe has released since they were last checked - read the release notes, confirm each change in Frappe's source, check that every cited function still exists, then propose edits and apply only the approved ones. Use when the user asks whether the rules are up to date with Frappe, what changed in Frappe since the last check, to update or enhance frappe-claude for a new Frappe release, or after a bench moves to a new Frappe version. Not for updating a bench or an app (bench-apps).
argument-hint: "[version to check up to]"
---

# Check the rules against Frappe's releases

Works on the `frappe-claude` repo only: never edits an app, Frappe or a bench. Read first:
`~/.claude/rules/frappe/index.md`, "Keeping this current". Every edit proposed here passes its checks: useful to any
Frappe app, no project named, the reason is Frappe's behaviour.

`<repo>` is the frappe-claude folder, `<skill>` is `<repo>/skills/frappe-release-check`.

## 1. Where things stand

- `git -C <repo> fetch && git -C <repo> status -sb`: when behind, say so and stop until it is pulled.
- [checked.md](checked.md): the last version checked, and what that check left out.
- The bench's version (`frappe/__init__.py`) and the latest release (`gh release list -R frappe/frappe -L 5`).

The check runs up to the latest release, or the version given. When the bench is behind it, read the source at the
release's tag (step 3), not on the bench. Nothing released since the last check: run step 4 only, and report.

## 2. Read the release notes

```bash
<skill>/scripts/fetch_notes.sh <last checked> <up to> <scratchpad>/notes
```

One file per release after the last checked. Read each one **whole**, breaking changes first: the notes have had more
than one layout, so a filter by heading or bullet can come out empty and look like "no changes". Sort every entry:

| Kind | Do |
|---|---|
| Breaking, or changes something a rule or skill says | Must be handled: go to step 3 |
| New hook, API, option or command an app developer would use | Candidate: go to step 3 |
| Fixes a bug a rule works around | Go to step 3, to limit the workaround to older versions |
| Changes only what users of the desk see, or a module's internals | Leave out; name the areas left out in the report |

## 3. Confirm each one in the source

Notes describe intent; the code decides. For each entry kept:

- Read the function at the release's tag, and at the one before to pin the version it arrived in:
  `gh api "repos/frappe/frappe/contents/<path>?ref=v<version>" -H 'Accept: application/vnd.github.raw'`.
  Run independent fetches in parallel.
- Compare `hooks.md` and the guides for agents (the `frappe-source` skill) between the two versions too: a change there
  may not be in the notes.
- Search the repo for what it touches (`grep -rn "<name>" <repo>/rules <repo>/skills <repo>/agents`).

What could not be confirmed is reported as such, never written as a rule.

## 4. Check what the rules cite

```bash
python3 <skill>/scripts/check_citations.py <repo> <bench>/apps/frappe
```

It lists each `file: function` citation whose function is no longer in that file. It proves a name exists, not that it
behaves the same. Look at each by hand: some cite an official app, or an older version on purpose.

## 5. Propose, then stop

Nothing is edited before the user approves. Show, shortest first:

1. **Fix**: what the rules say that is now wrong.
2. **Add**: the change, the version, the file it goes in.
3. **Enhance**: larger ideas, each with its reason. Suggest a new skill only for work that recurs.
4. What was left out, and what was not checked.

## 6. Apply what was approved

- Put each fact in one file, the narrowest that loads when it is needed: a rule scoped to a path, or a skill, before a
  rule that always loads. Others link to it.
- Write the version it applies from and the function that shows it. Older benches still use the rules: limit an old
  instruction to its versions rather than deleting it.
- Update [checked.md](checked.md): the version, the date, what was left out. Only the version actually read, never
  further.
- A new skill: its name in `rules/index.md` and `README.md` (with the counts), then run `<repo>/install.sh`.
- Run step 4 again, search the diff for project names, show `git diff --stat`, and leave it uncommitted.
