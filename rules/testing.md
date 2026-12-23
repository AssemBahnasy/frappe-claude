# Testing

- A change comes with tests for what it changes. A test checks behaviour, not the
  implementation.
- DocType tests sit beside the DocType (`test_<doctype>.py`, `IntegrationTestCase` from
  `frappe.tests`); cross-cutting tests go in `<app>/tests/`. Pure logic uses `UnitTestCase` and
  needs no site data.
- Tests create the records they need (helpers in `<app>/tests/utils.py` or test records) and do
  not depend on data someone entered on the site. No network, API keys or external services:
  patch them.
- A test of an endpoint's HTTP methods compares a tuple:
  `tuple(frappe.allowed_http_methods_for_whitelisted_func[fn]) == ("POST",)`. From 16.63.0 Frappe
  stores a tuple, where before it kept the list given to `methods=` (`frappe/__init__.py: whitelist`).
- Run from the bench root (the site needs `allow_tests`; set once with
  `bench --site <site> set-config allow_tests true`; if the project names a test site, tests run
  there, never on the development site):

  ```bash
  cd <bench>
  bench --site <site> run-tests --app <app>
  bench --site <site> run-tests --app <app> --doctype "<DocType>"
  bench --site <site> run-tests --app <app> --module <app>.tests.test_<x>
  ```

- From 16.66.0 `run-tests --app <app> --workers <N|auto>` runs test modules in parallel, each worker on a temporary
  copy of the site (`testing/parallel.py`). It needs the database's root login (MariaDB, PostgreSQL), and refuses
  `--debug`, `--profile` and `--force`; `--case` or a single module runs serially. Start with a small `N`: every
  worker is another site and Redis on the machine. A test that fails only this way relies on another having run first.
- Lint the changed files: `ruff check <files> && ruff format <files>`; `pre-commit run --files
  <files>` inside the app repo runs the same checks as CI.
- Every app's `.pre-commit-config.yaml` pins its hooks' Node: `default_language_version: {node: lts}`, added
  to a new app's file too (`bench new-app` leaves it out). Without it pre-commit skips a Node installed in the
  home folder (nvm; `pre_commit/lang_base.py: exe_exists`) and has nodeenv download the newest release, which
  broke prettier and eslint when that was an alpha (`27.0.0-alpha`, 2026-11-25). With `lts` it takes the
  current LTS release, on every machine and in CI.
- CI (`.github/workflows/ci.yml`) installs the app on a fresh site and runs its tests; it does
  not install other apps unless the workflow says so. When an app gains `required_apps`,
  update its CI to get those apps too.
- **CI is the judge, not the test site.** A site migrated for months keeps the columns of dropped fields (Frappe
  never drops them) and records its install once failed to make, so a test can pass there and fail on a fresh
  site. After a push, read its run (`gh run list -L 3`, `gh run watch <id>`); each run tests the whole branch, so
  the newest finished one is the branch's state. A change is done only when that run is green.
- Tests needing what a real site has after ERPNext's setup wizard (its UOMs, a Company) get it from the app's
  `before_tests` hook, as ERPNext and HRMS do (`hrms/tests/test_utils.py: before_tests`). Frappe runs only the
  tested app's hook (`testing/environment.py: _run_before_test_hooks`), so ERPNext's never runs for another app.
  No test relies on another having run first.
