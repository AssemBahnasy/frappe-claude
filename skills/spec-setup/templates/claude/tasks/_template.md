# <PFX>-S0xx · <one problem in a few words>

| Status | Depends on | Serves |
|---|---|---|
| To Do | <PFX>-S0xx, … (or —) | [<PFX>-P0xx](../prds/<PFX>-P0xx-name.md), [<PFX>-T0xx](../tdrs/<PFX>-T0xx-name.md) |

## What

One problem, in one sentence: a business case, a gap or a bug.

## Why

The PRD rules it carries out ("<PFX>-P012 rules 2–4"), or the code it fixes.

## How

Numbered, bottom-up in Frappe's order, only the layers it touches, each naming its file and function:

1. DocType: its approved fields table is linked.
2. Controller: this record's own rules.
3. Feature function: `<app>/<feature>/<concern>.py`.
4. Endpoint: `<app>/api/<concern>.py`.
5. Form script or page: its approved mockup is linked.
6. Tests.
7. Translations.

## Acceptance criteria

- From the PRD: "<PFX>-P012 criteria 1–3" (cited, not copied).
- Technical: migrate passes; a test for each criterion passes; …
- CI green on its pushed commit: run <id> on `<commit>` (<date>). Filled when the task is marked Done, never before.

## Blockers

What stops it starting: a task not Done, a mockup not approved. "None" if nothing.

## Open questions

Their IDs only, in [../prds/open-questions/](../prds/open-questions/README.md).
