# Data model

The ERD of `<scope>`, drawn from confirmed decisions only. Not drawn yet: it is drawn once the PRDs and TDRs it rests on
are settled, step by step.

When drawn, this folder holds one file per concern, and this README only indexes them:

| File | Holds |
|---|---|
| `overview.md` | How the modules' DocTypes connect, and the conventions every file here follows |
| `<module>.md` | One per module of this scope: its DocTypes as a Mermaid `erDiagram`, and the choices below. A module with a scope of its own keeps its file there, linked from the app's overview |
| `locks.md` | Where two users could claim the same record at once, and the lock that prevents it |

Each module file shows, for each DocType (built or planned):

1. Its links to other DocTypes and their cardinality.
2. Whether a part is a child table or its own DocType, and why.
3. Each extra link (a copied Link or a `fetch_from`, kept for permissions or reports without a join) and why.

`locks.md` names the row each lock takes (`frappe.db.get_value(..., for_update=True)`; Frappe's `check_if_latest` for
edits of one document). Each request is one database transaction in Frappe, committed at its end and rolled back on
any error (`frappe/app.py`), so a save that touches several records keeps them consistent without extra code.

Field lists belong to the DocType JSON, never here. A small app may keep everything in `overview.md` until a second
module appears.
