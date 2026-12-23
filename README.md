# frappe-claude

> **Claude Code rules, skills and agents for building on the Frappe framework, on any bench.**
> Type `/` to pick a skill, or just describe the job: Claude picks the matching skill on its own.

```
 ┌───────────────┬───────────────┬───────────────┬───────────────┐
 │  15 rules     │  20 skills    │  1 agent      │  1 hook       │
 │  how to work  │  /recipes     │  reviewer     │  guardrail    │
 └───────────────┴───────────────┴───────────────┴───────────────┘
```

Nothing here belongs to one project, app or suite, and every change keeps it so
([rules/index.md](rules/index.md), "Keeping this current"). A project keeps its own facts in its own repo
([rules/index.md](rules/index.md), "What a project states for itself").

---

## ⚡ Install in 30 seconds

```bash
git clone git@github.com:AssemBahnasy/frappe-claude.git ~/frappe-claude
~/frappe-claude/install.sh
```

`install.sh` links `rules/` to `~/.claude/rules/frappe`, each skill to `~/.claude/skills/<name>`, each agent to
`~/.claude/agents/` and each hook to `~/.claude/hooks/`, then registers the hooks in `~/.claude/settings.json`
(once; other settings are kept). It never overwrites a real file: it stops and names it.

| Then | Run |
|---|---|
| Get the latest | `git -C ~/frappe-claude pull` |
| A pull added a skill, an agent or a hook | `~/frappe-claude/install.sh` again |
| You edited a rule or skill through the links | commit and push here, so the other machine gets it |

---

## 🔤 How to read a command

| You see | It means |
|---|---|
| `<app>` | required: fill it in (`my_app`) |
| `[audit]` | optional |
| `[new \| adopt \| check]` | pick one mode, or none for the default |
| `PFX-S012` | a spec ID: scope prefix, kind (`P` PRD, `Q` question, `T` TDR, `S` task), number |

---

## 🧭 I want to…

| …do this | Type |
|---|---|
| start an app spec first | `/spec-setup <app>` |
| plan the next piece of work | `/plan-task <app> <feature>` |
| build a task | `/implement-task <app> PFX-S0xx` |
| add a DocType | `/new-doctype <app> <DocType Name>` |
| add an API method | `/new-endpoint <app> <concern> <method>` |
| add a report | `/new-report <app> <Report Name>` |
| fix data on every site | `/new-patch <app> <what it fixes>` |
| ship default records | `/seed-data <app> <what to seed>` |
| put the app in the desk | `/app-navigation <app>` |
| check that it works | `/bench-verify <app>` |
| translate new strings | `/translations <app>` |
| write the docs, once the app is built | `/app-docs <app>` *(only you can start this one)* |
| bring the docs up to date after changes | `/app-docs <app> update` *(only you)* |
| know how Frappe does X | `/frappe-source <X>` |
| bring these rules up to a new Frappe release | `/frappe-release-check` |
| commit | `/commit` *(only you can start this one)* |

---

## 🔁 The spec-driven loop

```
   owner's words
        │
        ▼
 ┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌──────────────┐   ┌───────────────┐
 │ /spec-setup │──▶│ PRDs + open │──▶│ TDRs, then  │──▶│  /plan-task  │──▶│/implement-task│
 │  the folders│   │  questions  │   │ engineering │   │  one problem │   │ build, verify │
 └─────────────┘   └─────────────┘   └─────────────┘   └──────┬───────┘   └───────┬───────┘
                    Assumed ──▶ Confirmed                     │ waited?           │ push
                    (only the owner confirms)                 ▼                   ▼
                                                       ┌─────────────┐     ┌─────────────┐
                                                       │ /groom-task │     │  CI green = │
                                                       │ still right?│     │    Done ✔   │
                                                       └─────────────┘     └─────────────┘
```

---

## 🧰 The skills

### 📐 Specs: decide before you build

| Command | What it does |
|---|---|
| `/spec-setup <app> [mode]` | Sets up and maintains an app's `.claude/` specs from the templates. Modes below |
| `/plan-task <app> <feature or problem> [scope]` | Reads the specs and the code, asks instead of assuming, writes one task file and its index row. Scope narrows it: `server only`, `without UI`. Never writes code |
| `/groom-task <app> <PFX-S0xx>` | Checks a planned task against today's code, specs and other tasks, lists the drift, rewrites the task. Never writes code |
| `/implement-task <app> <PFX-S0xx>` | Checks the readiness gate, builds bottom-up, verifies, ticks every acceptance criterion, stops for review. Done once CI is green on the pushed commit |

**`/spec-setup` modes**

| Mode | For |
|---|---|
| *(none)* or `new` | A new app: creates every folder and its rules, empty |
| `adopt` | An existing app: turns its plans into Assumed PRDs and open questions |
| `add-module <Module>` | Gives one module its own scope and prefix, and moves its specs there |
| `restructure` | Moves all of an app's specs into module scopes with prefixed IDs, in one pass |
| `check` | Compares the app's copy with the method: scopes, prefixed IDs, Done tasks' green CI |

### 🏗️ Build: one recipe per kind of thing

| Command | What it does |
|---|---|
| `/new-doctype <app> <DocType Name>` | Master, transaction, child table or single settings: proposed first, then created with Frappe's own exporter, migrated, tested |
| `/new-endpoint <app> <concern> <method>` | A thin whitelisted method in `<app>/api/`, its logic in the feature, permissions checked on the server, and a test |
| `/new-report <app> <Report Name>` | Picks Report Builder, Query Report or Script Report, then filters, permissions, chart and summary |
| `/new-patch <app> <short description>` | An idempotent patch in the right `patches.txt` section, tested with migrate |
| `/seed-data <app> <what to seed>` | Roles, default masters, settings and custom fields, from `data/*.json` through `install.py` |

### 🎨 Desk and UI

| Command | What it does |
|---|---|
| `/app-navigation <app>` | Apps-screen tile, dock buttons, sidebars and workspaces, as files the app ships |
| `/frappe-desk-icons` | Animated dual-tone icons in the app's sprite: find, design, draw, check, use, document |
| `/frappe-vue` | Vue 3 in the desk. Classic hosts (page, form, dialog) or, on 16.60+, an island page or a Vue Component field |
| `/frappe-multiselect-checkbox-editor` | A checkbox grid of many items on a record, with reusable profiles that expand onto it (like Role and Role Profile) |

### ✅ Verify and ship

| Command | What it does |
|---|---|
| `/bench-verify <app> [doctype or test module]` | Lint → migrate and build → tests → the browser → CI after the push → an honest report |
| `/bench-apps <app or repo url>` | Get, update or pin an app: is it already here, which tag is the release, what an update brings |
| `/commit [app ...]` | 🔒 **You start it, never Claude.** One commit per app repo, conventional message, pre-commit run |

### 🔎 Find out, then document

| Command | What it does |
|---|---|
| `/frappe-source <mechanism>` | How Frappe does it now: official docs, the bench's Frappe (version checked) and its guides for agents, then official apps. Also when to use Studio or Flow |
| `/frappe-release-check [version]` | What Frappe released since these rules were last checked, confirmed in its source, then proposed as edits. Changes nothing before you approve |
| `/app-docs <app> [mode]` | 🔒 **You start it, never Claude.** The app's `docs/`: short files, one concern each, checked against the code. The plan is shown before anything is written. Modes below |
| `/translations <app>` | Regenerates `main.pot`, syncs `locale/<lang>.po`, translates with the project's terms, compiles |

**`/app-docs` modes**

| Mode | For |
|---|---|
| *(none)* | `init` when the app has no docs, `update` when it has |
| `init` | The whole app, from its code and specs |
| `update` | Only what changed in the app since the docs were written; edits made by hand are kept |
| `doctype <DocType>` | One DocType's docs |
| `feature <name>` | A feature folder: an index and one file per concern |
| `audit` | Are the docs still true to the code? Reports only |

---

## 🛡️ Guardrails that run on their own

| | Name | What it does |
|---|---|---|
| 🤖 Agent | `frappe-reviewer` | Reviews uncommitted changes against every rule (Frappe way, app boundaries, DocType design, permissions, translations, tests) before you are asked to review. Read only |
| 🚧 Hook | `block-app-shell-edits.py` | Refuses `sed -i`, `perl -i` and `awk -i inplace` on files in a bench's `apps/`, so edits go through Read and Edit and the path rules load |

---

## 📏 The rules

Loaded in every session, or when a matching file is opened. The index is [rules/index.md](rules/index.md).

| Always | When a file matches |
|---|---|
| [workflow](rules/workflow.md) · how work is done, when to ask | [python](rules/python.md) · `*.py` |
| [frappe-way](rules/frappe-way.md) · look it up, reuse Frappe, global names | [form-scripts](rules/form-scripts.md) · `*.js`, `*.vue` |
| [architecture](rules/architecture.md) · layers and DRY | [doctypes](rules/doctypes.md) · `doctype/`, `report/`, `workspace/`, `sidebar/`, `dock/` |
| [translations](rules/translations.md) · `_()`, `__()`, `.po`, right to left | [doctype-layout](rules/doctype-layout.md) · `doctype/` |
| [ui](rules/ui.md) · mockups first, light and dark | [api](rules/api.md) · `api/`, `hooks.py` |
| [testing](rules/testing.md) · tests, lint, CI is the judge | |
| [docs](rules/docs.md) · `docs/`, only when you ask, one concern per file | |
| [spec-driven](rules/spec-driven.md) · PRDs, TDRs, tasks, readiness gate | |
| [git](rules/git.md) · one repo per app, conventional commits | |

---

## 📂 Building an app spec first

Every decision is written and confirmed before any code: what the business wants, then how it is built, then one
small task at a time. The method is [rules/spec-driven.md](rules/spec-driven.md); the templates are in
[skills/spec-setup/templates/](skills/spec-setup/templates/README.md).

| Folder in `apps/<app>/.claude/` | Holds | Written by |
|---|---|---|
| `prds/` | Business decisions, one per file (`FLT-P001`): rules, acceptance criteria | Claude drafts them **Assumed**; the owner makes them **Confirmed** |
| `prds/open-questions/` | What is not decided (`FLT-Q001`), each with Claude's assumed answer | Walked through one question at a time |
| `tdrs/` | Technical decisions hard to roll back and not settled by Frappe or these rules (`FLT-T001`) | Same statuses as PRDs |
| `engineering/` | The target architecture, and the data model (ERD) once the PRDs and TDRs are settled | Drawn from confirmed decisions only |
| `tasks/` | The work queue (`FLT-S001`), one problem each, with a readiness gate | `/plan-task`, then `/implement-task` |

Every ID carries its scope's three-letter prefix (`FLT` above), written whole everywhere, code and commits included.
A module whose specs grow gets the same four folders in `.claude/<module_folder>/` with its own prefix
(`/spec-setup <app> add-module <Module>`); what spans modules stays with the app.

### A new app, step by step

```bash
cd <bench> && bench new-app <app>
```

1. `/spec-setup <app>` creates `.claude/` with every folder and its rules, empty.
2. Describe the business in your own words. Claude writes Assumed PRDs and lists each assumption as an open question.
3. Answer the questions one by one; each answer confirms a PRD or makes a new one. Confirm each PRD's acceptance
   criteria.
4. TDRs, only for what passes the test in `tdrs/README.md`.
5. `engineering/`: the architecture map, then the ERD once the PRDs and TDRs are settled.
6. `/plan-task <app> <feature>`: one task, asked rather than assumed. `/groom-task <app> FLT-S00x` if it waited.
7. `/implement-task <app> FLT-S00x`: only when the task passes the readiness gate. Nothing is committed unless asked;
   the task is Done once its pushed commit passes CI.
8. When you want docs, usually once the app is complete, `/app-docs <app>` writes `docs/` from the specs and the code;
   `/app-docs <app> update` after later changes. No task writes them.

### An existing app

`/spec-setup <app> adopt` turns the app's plans and decisions into Assumed PRDs and open questions, and removes
nothing until the owner confirms. `/spec-setup <app> check` shows where the app's copy differs from the current
method and offers the updates, including the one-time prefix for specs numbered before prefixes (`P028` becomes
`FLT-P028`, its number unchanged).
