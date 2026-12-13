---
name: bench-apps
description: Get, update or pin a Frappe app on a bench - check whether it is already there, fetch a new one with bench get-app, find which branch or tag is the release, see what an update brings, update with bench update, pin to a tag. Use when the user asks to install, fetch, get, update, upgrade or pull an app, to move it to the latest release, or when bench get-app or bench update fails.
argument-hint: "<app or repo url>"
---

# Get, update or pin an app

Run from `<bench>`. Checked on bench 5.31 (`bench/app.py`, `bench/utils/bench.py`) and Frappe 16.64.0.

## 1. Is it already on the bench?

```bash
ls apps; cat sites/apps.txt
grep -m1 '^name' apps/<folder>/pyproject.toml   # the folder is named after this, not the repo
bench --site <site> list-apps
```

`get-app` clones into a folder named after the repo, then renames it to the `[project] name` in
`pyproject.toml` (`bench/utils/app.py: get_app_name`). If that folder exists, the rename fails
with `Directory not empty` and leaves the clone behind: delete the clone and update the existing
app (step 4). An app already here is never fetched again.

## 2. Get a new app

```bash
bench get-app --branch <branch> <repo-url>
bench --site <site> install-app <app>
```

Choose the branch first (step 3). On 16.61+ a failed `install-app` rolls back and can be run
again (`frappe/installer.py: install_app`).

## 3. Which branch or tag is the release

| App | Release line | Unreleased |
|---|---|---|
| Frappe's official apps (Frappe, ERPNext, HRMS, Payments, ...) | `version-16`, tagged `v16.x.y` | `develop` |
| Third-party apps | what their `README.md` or `RELEASING.md` says (often `main` with tags) | often `develop` |

A warning that a dependency "does not satisfy required version" compares the dependency's
`__version__` with the range in the app's `[tool.bench.frappe-dependencies]`
(`bench/app.py: validate_dependency`). It warns and carries on; only
`bench validate-dependencies` stops on it. An app whose `__version__` lags its branch sets it off for every app that depends on it (Payments reported `0.0.1` on `version-16` until
16.0.0, 2026-11-17); the branch is what matters.

## 4. See what an update brings

```bash
git -C apps/<app> fetch upstream --tags
git -C apps/<app> status --short                     # local changes block bench update
git -C apps/<app> log --oneline HEAD..upstream/<branch>
git -C apps/<app> describe --tags upstream/<branch>   # newest release on the branch
```

Read the app's `CHANGELOG.md` or GitHub releases for a large jump. For Frappe compare with
step 2 of the `frappe-source` skill.

## 5. Update

```bash
bench --site <site> backup          # bench update backs up every site too, unless --no-backup
bench update --apps <app>           # one app; bench update for all
```

| Flag | Does |
|---|---|
| `--apps` | Limits the **pull** only: requirements, build and migrate still run for every app and site |
| `--pull`, `--requirements`, `--build`, `--patch` | Only those steps (`--patch` migrates every site) |
| `--reset` | `git reset --hard upstream/<branch>`: discards local changes and commits |
| `--no-backup` | Skips the backups (a dev bench only) |
| `--force` | Allows a major version jump (15 → 16) |

`bench update` pulls the app's current branch from `upstream` (else the first remote), stops if
any app has local changes, and unshallows a `--depth 1` clone first (`bench/app.py: pull_apps`).
Stash build output with `git stash push -u` rather than `--reset` when unsure.

## 6. Pin to a release

```bash
git -C apps/<app> checkout v2.8.3
bench setup requirements && bench build --app <app> && bench --site <site> migrate
```

A pinned app has no branch, and `bench update` pulls the current branch: check the branch out
again before updating, or list the app in `sites/excluded_apps.txt` so updates skip it.

## 7. Report

The app, the version before and after (`__version__` and commit), the commands run, and any
migrate or build error with its output.
