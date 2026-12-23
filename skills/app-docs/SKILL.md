---
name: app-docs
description: Write a Frappe app's docs/ folder once the app is built, or bring existing docs up to date with what changed in the app since they were written - index, architecture, DocTypes, features, api, setup, navigation and tests, checked against the code. Only the user starts it, with /app-docs.
argument-hint: "<app> [init | update | doctype <DocType> | feature <name> | audit]"
disable-model-invocation: true
---

# App docs

**Only the user starts this**, when they want: usually once the app is complete, then again after it has changed. No
task, skill or agent writes `docs/` on its own (`rules/docs.md`).

Read first: `~/.claude/rules/frappe/docs.md` (layout, which docs a change touches) and
`architecture.md` (what separation-of-concerns docs must say). Templates:
[references/templates.md](references/templates.md).

**Always split by concern** (`rules/docs.md`, "Separation of concerns applies to docs"): a topic
is a folder with an index `README.md` and one short file per concern, under about 60 lines each.
Do this by default; the user should never need to ask.

## Pick the mode

| Called with | Do |
|---|---|
| nothing, and the app has no `docs/README.md` | `init` |
| nothing, and it has one | `update` |
| `doctype <DocType>`, `feature <name>` | Only that topic, new or existing; the marker below stays as it is |
| `audit` | Report only, change nothing |

For an app built spec first, read its specs too (`.claude/`): a decision comes from a Confirmed PRD or TDR, what is
built from the code, and each page names the ones it comes from ("Rules: `<PFX>-P005`"). Where a spec and the code
differ, ask; never document a planned thing as built.

## The marker

`docs/README.md` ends with the commit the docs describe:

```
Docs describe the app at commit `<full sha>` (<date>).
```

`init` and `update` write it, and `update` starts from it. Docs describe committed code: when the app has uncommitted
changes outside `docs/`, name them and ask whether to go on without them or wait for the commit.

## Plan, then wait for the user's yes

Nothing is written before the plan is approved. List each topic, its concerns and the file for each:

```
docs/collection-trips/
├── README.md        index
├── fields.md        the fields that matter
├── rules.md         validations and the functions enforcing them
├── status.md        the states and what moves a trip between them
├── form.md          what the form shows and does
└── permissions.md   who can read, create, submit
```

For an `update`, the plan is a table: what changed in the app | the doc | new, edit, move or remove. Name what will
not be documented, and why.

## init: the whole app

1. Read the app: `hooks.py`, `modules.txt`, every DocType JSON (`find <app> -name '*.json' -path
   '*doctype*'`), the controllers, feature packages, `api/`, `utils/`, `public/js/`, reports, the desk files, the
   patches, the tests.
2. Plan the tree of `rules/docs.md`: the architecture files, `doctypes/README.md`, a folder per feature, `api/`,
   `setup/`, `navigation/`, `tests/`, and `translations.md` when the app corrects a Frappe translation. Leave out
   what the app has nothing for.
3. Write each file from its template, only what is true in the code now; every rule names the function that enforces
   it (`validate_containers`, `utils/trips.close`).
4. An app with its own icon sprite gets a sheet of it in `docs/navigation/`:
   `python3 ~/.claude/skills/frappe-desk-icons/scripts/preview.py <sprite> <bench>/apps/<app>/docs/navigation/icons.png`
   (again in an `update` that changed the sprite).
5. Run the `audit` checks, fix what they find, write the marker.

An app documented while still unfinished: say in `docs/README.md` what is not built yet.

## update: the app changed since its docs

1. **Find the base**: the marker's commit, when `git merge-base --is-ancestor <sha> HEAD` succeeds. No marker, or a
   commit no longer in the history (a squash or rebase): there is no safe base, so run every `audit` check on the
   whole app, plan from its findings, and say so.
2. **List what changed**, from the app's folder:

   ```bash
   git log --oneline <base>..HEAD -- . ':!docs'
   git diff --name-status -M <base>..HEAD -- . ':!docs'
   ```

   Read the diffs, not only the names; commit messages often give the reason. For specs, look for PRDs and TDRs newly
   Confirmed, or Superseded: search `docs/` for each superseded ID.
3. **Map each change to its docs** with the table "Which docs a change touches" (`rules/docs.md`). Then search
   `docs/` for every renamed or removed DocType, field, function, endpoint, role and setting: a page elsewhere may
   name it.
4. **Keep what people wrote.** `git log <base>..HEAD -- docs` shows edits made by hand since (its oldest commit is
   usually the last `/app-docs` run being saved). Change only the lines
   the app's change made untrue and add what is new; keep the page's structure and wording. Where a hand-written line
   contradicts the code, ask. Remove a page only when what it describes is gone, and only as the plan said.
5. **Plan and wait**, then write. A change nobody using or maintaining the app would notice (formatting, a refactor
   with the same names) needs no doc.
6. Run the `audit` checks on the whole of `docs/`, then move the marker to the commit documented.

Nothing to document: say so, and only offer to move the marker.

## doctype / feature: one topic

Find its rows in "Which docs a change touches", write or update each doc from its template, and add new files to their
folder's `README.md` and to `docs/README.md`. The marker stays: the rest of the docs were not checked.

## audit: are the docs current?

Reads and reports, changes nothing. Check:

- no file is longer than about 80 lines, and no `README.md` holds content beyond its index;
  split any that are:

  ```bash
  find <bench>/apps/<app>/docs -name '*.md' -exec wc -l {} + | awk '$1 > 80 && $2 != "total"'
  ```

- every DocType in the code has a row in `doctypes/README.md` and a doc; no doc describes a
  DocType, field or function that no longer exists (`grep` each named function);
- every `api/` module has an `api/` doc;
- every file in `utils/` and `public/js/utils/` has a row in `code-organization.md`;
- every Link or import to another app has a row in the contracts table, and matches the
  project's agreed table, if it has one;
- every relative link resolves:

  ```bash
  cd <bench>/apps/<app>/docs
  grep -rnoE '\]\(([^)#]+)' --include=*.md . | while IFS=: read -r f l m; do
    t="${m#](}"; case "$t" in http*) continue;; esac
    [ -e "$(dirname "$f")/$t" ] || echo "$f:$l broken -> $t"; done
  ```

- the marker is there, and what has changed since it (`update`, steps 1 and 2).

List what is wrong, most misleading first, and suggest `/app-docs <app> update`.

## After writing

Report the files written, changed and removed, and the audit's result. Leave them uncommitted: the user reviews, then
commits them on their own (`docs: ...`), apart from code.
