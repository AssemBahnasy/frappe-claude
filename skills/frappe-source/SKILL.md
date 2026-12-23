---
name: frappe-source
description: How to find how Frappe does something now before building, creating or customising it - official docs and wiki, the bench's own Frappe source (after checking its version against the latest release), and official apps (ERPNext, HRMS, CRM, Helpdesk, Insights, LMS, Builder) on the bench or on GitHub at the matching branch. Also Frappe's own guides for agents, and when to use Studio or Flow. Use before using any hook, framework API, DocType option, desk UI or build mechanism you have not checked in this session, or when the user asks "how does Frappe do X", "is there a hook for", "where does Frappe", or for a Studio app, a Flow agent or an AI tool.
argument-hint: "<mechanism>"
---

# Look up how Frappe does it now

The order and the reasons are in `rules/frappe-way.md` ("Look up how Frappe does it now").
This is how.

## 1. Official docs and wiki

| Source | Where |
|---|---|
| Framework docs | https://docs.frappe.io/framework |
| Studio docs | https://docs.frappe.io/studio |
| ERPNext, HR docs | https://docs.frappe.io/erpnext, https://docs.frappe.io/hr |
| Frappe wiki (migration guides, release notes) | https://github.com/frappe/frappe/wiki |
| Docs inside the repo | `apps/frappe/hooks.md`, `apps/frappe/ui/README.md` and `ui/island/decisions/`, a feature's own `README.md` |

Docs describe intent and can lag the code or run ahead of the bench. Note their version or
date when you use them.

## 2. The bench's version, against the latest release

```bash
cd <bench>/apps/frappe
git branch --show-current
grep -m1 __version__ frappe/__init__.py
git log -1 --format='%h %cd' --date=short
git ls-remote --tags --refs https://github.com/frappe/frappe 'v16.*' | sed 's#.*/##' | sort -V | tail -1
```

Same for an official app (`apps/<app>/<app>/__init__.py`). If the bench is behind, tell the user
which release adds what you need; never use a feature the bench lacks.

## 3. The bench's Frappe source

| Looking for | Where |
|---|---|
| A hook and what it does | `apps/frappe/hooks.md`, then `grep -rn "get_hooks(\"<hook>\"" frappe/` |
| DocType save/submit lifecycle | `frappe/model/document.py` (`run_method`, `_validate`, `insert`, `save`, `submit`) |
| DocType JSON options | `frappe/core/doctype/doctype/doctype.json`, `docfield/docfield.json` |
| File sync on migrate | `frappe/model/sync.py`, `frappe/modules/import_file.py` |
| Patches | `frappe/modules/patch_handler.py` |
| Permissions | `frappe/permissions.py`, `frappe/model/db_query.py` |
| Whitelisting, rate limits | `frappe/__init__.py` (`whitelist`), `frappe/rate_limiter.py` |
| Desk navigation (dock, sidebar, workspace) | `frappe/desk/doctype/{dock,sidebar,workspace}/`, `frappe/public/js/frappe/ui/sidebar/` |
| Pages, islands (16.60+) | `frappe/core/doctype/page/page.py`, `frappe/utils/island.py`, `frappe/public/js/frappe/ui/island/`, `ui/` |
| Form JS API (`frm.*`) | `frappe/public/js/frappe/form/form.js`, `script_manager.js` |
| CLI commands, build | `frappe/commands/*.py` (`@click.command`), `frappe/bundler.py`, `esbuild/` |
| Tests base classes | `frappe/tests/classes/` |
| Studio (16.60+) | `frappe/studio/`, `studio/` |
| Flow (16.60+) | `frappe/flow/` (`lib/agent.py`, `lib/tool.py`, `lib/trigger.py`), `flow/README.md` |
| Boilerplate for new files | `frappe/core/doctype/doctype/boilerplate/`, `frappe/utils/boilerplate.py` |

```bash
cd <bench>/apps/frappe
grep -rn "<name>" frappe --include=*.py | grep -v /tests/ | head
grep -rn "<name>" frappe/public/js | head
```

### Frappe's own guides for agents

Frappe ships guides written for coding agents. Read the bench's copy, which matches the code that runs; never copy
one into an app or into these rules. Find new ones after an update:
`git ls-files | grep -E '(CLAUDE|AGENTS|SKILL|PHILOSOPHY)\.md$'`.

| Before | Read, in `apps/frappe/` |
|---|---|
| Building or editing a Studio app or page (16.60+) | `skills/studio-app-building/SKILL.md`, then the files it names |
| Building Vue from `@framework/ui` or frappe-ui | `ui/PHILOSOPHY.md` (component design), `ui/CLAUDE.md` (which package is which) |
| Island design questions (16.60+) | `ui/island/decisions/` |

`ui/CLAUDE.md` and `studio/AGENTS.md` are for people changing Frappe itself: take their facts about the code. Their
working instructions (when to use subagents, which stories to update) don't apply to an app.

### Studio and Flow: when to use them

Both are part of Frappe from 16.60 and optional: propose one only when the need below fits, and agree it first.

**Studio** (beta: Studio App has `beta` set) builds Vue apps and portals visually, at their own route outside the desk.

- Use it for a portal or small app made of pages over DocTypes. Desk screens stay forms, reports, workspaces, or the
  `frappe-vue` skill; a large frontend with its own build stays a separate SPA.
- To ship one with an app, make it **standard** (`is_standard`, `frappe_app`; developer mode): its files are in
  `<app>/studio/<studio_app>/`, in git. A custom one lives only on the site.
- The `studio_app_boot` hook gives a published app its starting data (`hooks.md`, Studio).

**Flow** runs AI agents that act on the site with the permissions of the session's user.

- Use it when users should ask in plain language, or an agent should do work that needs judgement. A fixed rule stays
  code, a Workflow or a scheduled job.
- An app ships agents, tools and triggers through the `flow_agents`, `flow_tools` and `flow_triggers` hooks
  (`flow/README.md`, `frappe/flow/lib/`).
- A `@tool` is an endpoint: thin, typed arguments, a docstring the model reads, permissions checked
  (`frappe.get_list`, `check_permission`), logic in the feature. One that writes, sends or deletes sets
  `requires_confirmation=True`, which is off by default; a slow one sets `background=True` (`lib/tool.py: tool`).
- The site owner chooses the model and gives its key (Flow Provider, Flow Model); never ship a key. Records an agent
  reads may be sent to that provider, so agree which DocTypes it may reach.
- `skills/<name>/SKILL.md` at an app's root is given to Flow's assistant and, from 16.64.0, published to connected AI
  tools (`frappe/mcp/skills.py`). It is for the app's users: developer notes stay in `.claude/`, no secrets in either.
- Tests patch the model call: no network and no key ([testing.md](../../rules/testing.md)).

## 4. Official apps: how the Frappe team uses it

On the bench (`ls <bench>/apps`): read them in place, after checking their version (step 2).

Not on the bench: read them on GitHub, at the branch matching the bench's Frappe
(`version-16` if it exists, else `main` / `develop`):

```bash
git ls-remote --heads https://github.com/frappe/<app> | sed 's#.*refs/heads/##'
dir=$(mktemp -d) && git clone -q --depth 1 --branch <branch> https://github.com/frappe/<app> "$dir/<app>"
grep -A3 'frappe-dependencies' "$dir/<app>/pyproject.toml"   # the Frappe range it supports
```

Read the clone only: never install it, run its scripts or `yarn install` in it. For a few files,
`gh api repos/frappe/<app>/contents/<path>?ref=<branch>` avoids the clone.

Skip an app whose Frappe range does not include the bench's version, or say it shows an
older way. Never import from or edit official apps; respect their licences (ERPNext and HRMS
are GPL-3.0).

## 5. Record what you found

Say which sources you checked and at which versions. Cite the file and function in the
proposal, the spec or the report (`frappe/model/sync.py`, `APP_ROOTED_DOCTYPES`), so the next reader can check it too.
