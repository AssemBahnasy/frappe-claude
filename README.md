# frappe-claude

Claude Code rules, skills and agents for any development on the Frappe framework, on any bench.
Nothing here belongs to one project: a project keeps its own facts in its own repo
([rules/index.md](rules/index.md), "What a project states for itself").

## Install on a machine

```bash
git clone git@github.com:AssemBahnasy/frappe-claude.git ~/frappe-claude
~/frappe-claude/install.sh
```

The script links `rules/` to `~/.claude/rules/frappe`, each skill to `~/.claude/skills/<name>`,
each agent to `~/.claude/agents/` and each hook to `~/.claude/hooks/`, and registers the hooks in
`~/.claude/settings.json` (once; other settings are kept). Run it again after a pull that adds a
skill, an agent or a hook.

## Update

```bash
git -C ~/frappe-claude pull
```

Edits made through the links land in this repo: commit and push them to reach the other machine.

## Layout

| Path | Holds |
|---|---|
| `rules/` | Index and rules, loaded in every session (`paths:` rules on matching files) |
| `skills/` | Recipes, invoked as `/<name>` |
| `agents/` | `frappe-reviewer` |
| `hooks/` | `block-app-shell-edits.py`: refuses `sed -i`, `perl -i`, `awk -i inplace` on files in a bench's `apps/`, so edits go through Read/Edit and the path rules load |

## Building an app spec first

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

### Specs per module

The folders above are the app's own scope. A module whose specs grow gets a scope of its own: the same four folders
in `.claude/<module_folder>/`, with its own prefix. `/spec-setup <app> add-module <Module>` creates it and, on your
yes, moves the specs that decide that module into it, their IDs unchanged. What spans modules stays with the app.

`/spec-setup <app> restructure` does it for the whole app in one pass, for specs never split by module, split by hand
into other folders, or numbered without prefixes: one table of scopes, prefixes and where each spec goes for your
yes, then the moves (`git mv`), the prefixes (numbers unchanged) and the citations rewritten in the specs and the
code.

### A new app

```bash
cd <bench> && bench new-app <app>
```

1. `/spec-setup <app>`: creates `.claude/` with every folder and its rules, empty.
2. Describe the business in your own words. Claude writes Assumed PRDs and lists each assumption as an open question.
3. Answer the questions one by one; each answer confirms a PRD or makes a new one. Confirm each PRD's acceptance
   criteria.
4. TDRs, only for what passes the test in `tdrs/README.md`.
5. `engineering/`: the architecture map, then the ERD once the PRDs and TDRs are settled.
6. `/plan-task <app> <feature>`: one task, asked rather than assumed. `/groom-task <app> FLT-S00x` if it waited.
7. `/implement-task <app> FLT-S00x`: only when the task passes the readiness gate; builds bottom-up, verifies with
   `/bench-verify`, checks each acceptance criterion, then stops for review. Nothing is committed unless asked. The
   task is Done once its pushed commit passes CI.
8. At release, `/app-docs` writes `docs/` from the specs and the code. Until then `docs/` stays frozen.

### An existing app

`/spec-setup <app> adopt` turns the app's existing plans and decisions into Assumed PRDs and open questions, and
removes nothing until the owner confirms. `/spec-setup <app> check` compares an app's copy of the rules with the
current templates and offers the updates, including the one-time prefix for specs numbered before prefixes (`P028`
becomes `FLT-P028`, its number unchanged).

On the other machine, after `git pull`, run `install.sh` again so the new skills are linked.
