---
name: spec-setup
description: Set up spec-driven development in a Frappe app's `.claude/` folder - PRDs, open questions, TDRs, engineering and tasks - from frappe-claude's templates; give a module its own scope of specs; restructure an app's specs into module scopes with prefixed IDs; move an existing app to the method; or check an app's copy against the current method (scopes, prefixed IDs, Done tasks' green CI). Use when the user says "set up specs", "spec-driven", "/spec-setup <app>", "start PRDs for this app", "specs per module", or starts a new app that should be built spec first.
argument-hint: "<app> [new | adopt | add-module <Module> | restructure | check]"
---

# Set up spec-driven development

The method is [../../rules/spec-driven.md](../../rules/spec-driven.md): its Scopes and Spec IDs sections decide the
layout and the IDs. The templates are in [templates/](templates/README.md), laid out exactly as they land in
`<bench>/apps/<app>/.claude/`. They are copied, not linked, so the specs travel with the app's repo and read the same
to anyone without frappe-claude.

## Rules

1. Never overwrite, move or delete a file in the app without the owner's yes; show what would change first.
2. Replace every placeholder (the table in `templates/README.md`). Leave the indexes empty: no PRD, question, TDR or
   task is invented.
3. A prefix is proposed, never chosen alone: three capital letters, unique in the app, never the start of one of its
   naming series or `autoname` formats. Read those first:

   ```bash
   cd <bench>/apps/<app>
   grep -rhoE '"(autoname|options)": "[A-Z]{2,5}-' --include=*.json <app> | sed 's/.*"//' | sort -u
   ```

4. A project's own facts (its suite, apps, languages, glossary) stay in the project's rules; the app's
   `.claude/README.md` links to them, never copies them.
5. Leave everything uncommitted unless the owner asks.

## new: a new app

1. Check `<bench>/apps/<app>/.claude/` does not hold these folders yet; if it does, use `check`.
2. Propose the app's prefix (rule 3) and get the owner's yes.
3. Copy `templates/claude/` into `.claude/`, filling the placeholders. The scopes table lists every module of
   `<app>/modules.txt`, each in the app's scope.
4. Add one line to `docs/README.md`, if the app has one: frozen during development, specs in `../.claude/`.
5. Report the tree created, then ask the owner to describe the business in their own words: the first PRDs are
   written from that, every one Assumed, every assumption an open question.

## adopt: an existing app

1. Read what the app already has: its `.claude/` plans and decisions, its `docs/`, its code.
2. Run `new` for the missing folders.
3. Turn each decision found into an Assumed PRD (or TDR when it passes the test in `tdrs/README.md`), naming where it
   came from, and each gap or undecided point into an open question. "Already in place" names the code.
4. Walk the questions with the owner one by one. Remove old plan files only once the owner confirms that everything
   in them is now in a PRD, TDR or question (git history keeps them).

## add-module: give a module its own scope

1. Check the module is in `<app>/modules.txt`; its folder is its code folder (`<app>/<module_folder>/`).
2. Propose its prefix (rule 3) and get the owner's yes.
3. Create `.claude/<module_folder>/`: `templates/module/README.md` as its `README.md`, and the four folders of
   `templates/claude/` beside it, filled for the module. Update its row in the app's scopes table.
4. List the specs of the app's scope that decide this module (PRDs, TDRs, open questions, tasks, its ERD file), one
   line each with the reason, and leave the ones spanning modules where they are. A Done task that spans modules
   stays where it is; it is never split.
5. On the owner's yes, and once the specs are frozen (`restructure` step 0), move them with `git mv` (history follows
   them), their IDs unchanged; a spec numbered before prefixes gains the module's prefix now, its number unchanged.
   Move their index rows, rewrite their citations (step 4 of `restructure`), fix every relative link that pointed to
   them, and run `check`.

## restructure: move an app's specs into module scopes, in one pass

For an app whose specs were never split by module (all in `.claude/`), or were split by hand into folders that are
not module scopes, or numbered without prefixes. The decisions stay as written; only folders, prefixes and links
change.

0. **Freeze the specs first.** Moving and renaming every spec collides with any commit to a spec from another machine
   or person, and their next pull fails on files that are no longer there. Ask the owner to have everyone working on
   the app push and pause spec and code-comment edits. Then fetch: start from a working tree level with the remote
   branch, with no uncommitted spec changes. Steps 3–5 land as one commit, pushed at once; report that everyone must
   pull before their next edit, and only then is the freeze over.
1. **Read** every spec wherever it is, every module of `modules.txt`, and the app's naming series (rule 3).
2. **Propose one table** for the owner: each scope (the app's, and each module that gets one) with its folder and
   prefix; then each spec (PRD, question, TDR, task, ERD file) with its scope and the reason. A spec spanning modules
   goes to the app's scope; a Done task that spans modules stays whole. A hand-made folder maps to the module it
   covers, or is split by spec when it covers several.
3. **On the owner's yes**, create the missing scopes from the templates, `git mv` each spec into place, and give each
   spec numbered before prefixes its new scope's prefix, its number unchanged. Rebuild each scope's indexes and next
   free numbers, and the scopes table.
4. **Rewrite the citations** in the specs, the code and `docs/` to the full IDs. Find them with
   `grep -rnE '(^|[^A-Za-z0-9-])[PQTS][0-9]{3}\b' <app> docs .claude`: any first digit, since questions pass `Q099`.
   - **Another app's IDs stay as written.** Specs ported from another app or suite cite its numbers ("the suite's
     P040", "`core_setup` P010"); find these first (the specs' origin notes name the sources) and keep them out.
   - **A citation that names its scope maps directly**, in every form it was written: "operation P012",
     "Balady's P007", "operation task S023", the name and the ID split over two lines. A name with `'s`, or with
     task, PRD or question between, is still a name.
   - **One that names none:** in a spec it means the spec's own folder; in code, the only scope holding that number,
     else the file's module. In a shared folder (`utils/`, `tests/`, `api/`) read it in context and list the readings
     for the owner, never guessed.
   - **Link targets follow the file they point to**, not the text: resolve each against the linking file's old place.
   - A script may do this rewrite (the one exception to editing app files with Read and Edit): run it dry first, from
     a clean tree, and check its result, code lines differing only in IDs and paths. Old commit messages stay as they
     are.
5. **Check, then report.** Every relative link resolves (a template's placeholder link excepted). Every prefixed ID
   cited exists in its scope, as a file name or a question row, except next free numbers, dropped IDs and examples:
   one that does not exist is a citation sent to the wrong scope, so read it and fix it. The only bare IDs left are
   other apps'. Run the app's tests and lint on the changed code, then `check`, and report what moved and what was
   corrected by hand.

## check: an app already set up

1. **Method.** Compare each scope's README files and templates with the templates (the app's with `claude/`, each
   module's with `module/README.md` and `claude/`), and the method version with `templates/README.md`. Report each
   difference: a newer method rule, or the app's own deliberate change (keep that).
2. **Scopes.** Every module of `modules.txt` has one row in the scopes table; each module folder exists; each prefix
   passes rule 3 against today's naming series.
3. **IDs.** Every spec file, index row and citation has the form `<PFX>-<kind><nnn>`, and every ID cited exists in
   its scope (`restructure` step 5 lists the exceptions). Specs numbered before prefixes
   gain, once, their scope's prefix with their number unchanged (`rules/spec-driven.md`, Spec IDs, rule 5). Settle
   their scope first: when some of them belong to a module's scope, or sit in hand-made folders, run `restructure`
   instead, so none takes the app's prefix and then keeps it in a module. Otherwise list the renames and the
   citations to rewrite (`restructure` step 4).
4. **Done tasks.** A task is Done only with a green CI run recorded in it (`rules/spec-driven.md` rule 7). In every
   scope, list the Done tasks, those without a CI line, and each line's run:

   ```bash
   cd <bench>/apps/<app>
   done=$(grep -rlE '^\| Done \|' .claude --include='*-S[0-9][0-9][0-9]-*.md')
   grep -LE 'CI green .*run [0-9]+ on `[0-9a-f]{7,40}`' $done          # Done with no CI line
   grep -hoE 'run [0-9]+ on `[0-9a-f]{7,40}`' $done | sort -u          # the runs to verify
   gh run view <id> --json conclusion,headSha --jq '"\(.conclusion) \(.headSha)"'
   ```

   Report each Done task whose line is missing, whose run is not `success`, or whose run's commit is not the one
   written, and each whose status in its file and its index row differ. Never mark one Done or take it back alone: for
   each, the owner chooses between recording a green run and setting it back to In Progress. A task Done before this
   rule may record a later green run on the default branch whose commit contains its code
   (`git merge-base --is-ancestor <task commit> <run commit>`), written "run <id> on `<commit>`, which includes it".
5. Update only what the owner approves; update the app's method version line.
