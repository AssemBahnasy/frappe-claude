# Data model

Not drawn yet: the ERD is drawn once the PRDs and TDRs it rests on are settled, step by step.

When drawn, it shows each DocType (built or planned) with:

1. Its links to other DocTypes and their cardinality, as a Mermaid `erDiagram`.
2. Whether a part is a child table or its own DocType, and why.
3. Each extra link (a copied Link or a `fetch_from`, kept for permissions or reports without a join) and why.
4. Where two users could claim the same record at once, and the lock that prevents it
   (`frappe.db.get_value(..., for_update=True)`; Frappe's `check_if_latest` for edits of one document).

Each request is one database transaction in Frappe, committed at its end and rolled back on any error
(`frappe/app.py`), so a save that touches several records keeps them consistent without extra code.
