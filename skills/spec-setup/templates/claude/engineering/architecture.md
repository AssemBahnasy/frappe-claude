# Architecture

Where each part of `<scope>` lives, built or planned. The layers and what each may call are frappe-claude's
`architecture.md`; this file only places `<scope>`'s parts in them. Drawn from confirmed decisions only.

## Modules

| Module | Folder | Holds | Status | From |
|---|---|---|---|---|

## Packages, by layer

| Layer | Package | Holds | Status | From |
|---|---|---|---|---|

Layers: Endpoints (`api/`), Features (`<feature>/`), Integrations (`integrations/<service>/`), Shared (`utils/`).
Status: Planned, Built in part, Built. From: the PRD or TDR it comes from.

## Between apps

What `<app>` requires and who reaches it, from its `hooks.py: required_apps` and the project's agreed directions.
