---
paths:
  - "**/doctype/**"
  - "**/report/**"
  - "**/workspace/**"
  - "**/sidebar/**"
  - "**/dock/**"
---

# DocTypes and other synced records

## Creating and changing

- Create DocTypes the Frappe way: in the desk on `<site>` (developer mode is on), or with the
  `new-doctype` skill, which writes the same files. Never hand-write a DocType's folder without
  its `__init__.py`, `.py`, `.js` and `test_*.py`.
- When a JSON file is edited by hand, bump its `modified` (to now, never a future date), or
  `bench migrate` skips it.
- Run `bench --site <site> migrate` after every DocType change, and read its output.
- A rename or a change to existing data needs a patch (the `new-patch` skill), never a manual fix on the
  site. Renaming a standard DocType needs developer mode: from 16.63.0 moving its files is refused
  outside it (`doctype.py: check_doctype_files_writable`).

## Design

- `module` is the app's module; `custom` is 0.
- Naming: choose deliberately (`naming_rule`): naming series `PREFIX-.YYYY.-.#####` for
  transactions, `field:` for masters with a natural unique code, `hash` only for internal rows.
- Use `Link` fields to masters (never `Data` holding a name), `Select` only for a fixed list that
  will not grow; a list the user maintains is a master DocType.
- Transactions that must not change once done are submittable (`is_submittable`) and use
  `docstatus`; add `amended_from` as Frappe generates it.
- Mark `reqd`, `unique`, `in_list_view`, `in_standard_filter`, `search_index` on purpose. Add
  `search_index` to links that lists filter on.
- Values that vary by language are a child table with a `Language` link, never one field per
  language (`translations.md`).
- Quantities have a `uom` link; amounts have a `Currency` field with `options` pointing at a
  currency field.
- Every DocType has role permissions in its JSON. Roles are app-specific (`Fleet Planner`,
  `Fleet Dispatcher`, ...) and created in `install.py` or as fixtures; agree new roles with the
  user.
- Child tables are named after their parent (`Service Visit Stop` for `Service Visit`). A child
  table holds no Table field of its own (Table MultiSelect is allowed); saving refuses it from
  16.63.0 (`doctype.py: check_child_table_option`).
- A Float, Currency or Percent field's `length`, when set, is between 21 and 65; saving refuses
  other values from 16.63.0 (`doctype.py: validate_decimal_length`).
- `precision` alone on such a field is display only: from 16.64.0 the column keeps at least 9
  decimals. To store fewer, set `length` too; then `precision` is the stored scale
  (`database/schema.py: get_definition`).

## Before creating a DocType

Propose it first: name, app and module, naming, a fields table (fieldname, type, options, reqd),
the form's layout ([doctype-layout.md](doctype-layout.md)), permissions. Build it only once the user approves.
