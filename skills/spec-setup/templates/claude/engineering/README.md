# Engineering

The whole of `<scope>` as one picture, built and planned, drawn from the confirmed PRDs and TDRs. It never repeats
the rules every Frappe app follows: those are frappe-claude's (`~/.claude/rules/frappe/`), above all
`architecture.md` for the layers (UI → `api/` endpoints → feature packages → DocType controllers; integrations alone
talk to outside services) and what each layer may call.

| File | Holds | Does not hold |
|---|---|---|
| [architecture.md](architecture.md) | Each module and feature package, built or planned, with the PRD or TDR behind it | The layer rules (frappe-claude's) |
| [data-model/](data-model/README.md) | The ERD, one file per module plus an overview and the locks: every DocType, its links and their cardinality, child table or own DocType, each extra link and why, where a row lock is needed | Field lists: the DocType JSON |

Both are drawn only from confirmed decisions; an Assumed PRD or TDR adds nothing here. In the app's scope they cover
the whole app: every module's place, and how the modules' DocTypes connect. A module with a scope of its own keeps its
packages and its ERD file in its own `engineering/`, linked from here.
