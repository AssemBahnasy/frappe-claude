# How work is done

- **One step at a time.** Build one step, verify it (the `bench-verify` skill: migrate, build,
  tests, the browser where it shows), then stop for review before the next. A list
  of fixes approved as a whole is done in one go.
- **Ask before deciding the user's design.** A new DocType, a field that changes a record's
  meaning, a link between two apps, or a new screen is proposed first (fields table or
  mockup) and built only once approved.
- **UI needs an approved mockup** before any implementation code ([ui.md](ui.md)).
- **Open app files with Read, change them with Edit or Write**, never with `cat`, `sed`, `awk`
  or a script. The path rules (python.md, api.md, doctypes.md, doctype-layout.md,
  form-scripts.md) load only when Read, Edit or Write touches a matching file; Bash skips them.
  Searching with `grep` is fine; Read the file before changing it. Files a Frappe command writes
  (migrate, `bench build`, the DocType exporter) are exempt, and so is the citation rewrite of the
  `spec-setup` skill's `restructure` (hundreds of IDs, by a script run dry first).
- **Look up how Frappe does it now** before any build, creation or customisation: official docs,
  the bench's Frappe after checking its version, then official apps at a matching version
  ([frappe-way.md](frappe-way.md), the `frappe-source` skill). Cite the file or function in
  the proposal or the report.
- **Never write `docs/` as part of a change.** Only the user has it written, with `/app-docs` ([docs.md](docs.md));
  a change is done without it.
- **Tests ship with the change** ([testing.md](testing.md)).
- **Stay inside the task's app.** Never edit `frappe/` (core) to make an app work; never edit
  another app in passing — say what it needs and ask.
- **Leave work uncommitted** unless the user says to commit ([git.md](git.md)).
- **Report honestly.** If migrate, a test or the build fails, say so with the output. Never call
  something verified that was not run.
