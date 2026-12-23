---
paths:
  - "**/api/**"
  - "**/hooks.py"
---

# Endpoints, hooks and permissions

## Whitelisted endpoints

- They live in `<app>/api/<concern>.py`, one file per concern, and only check access and inputs,
  then call the feature package. No business logic in an endpoint.
- `@frappe.whitelist()` with type-hinted arguments; `methods=["POST"]` for anything that writes.
  `allow_guest=True` only when the user asks, with `@rate_limit(...)` below the decorator. From 16.66.0
  `@frappe.whitelist(allow_guest=True, rate_limit=None)` marks a guest method as deliberately not limited; it sets
  no limit, any other value raises `TypeError`, and older versions refuse the argument (`__init__.py: whitelist`).
- A method Frappe calls on the app's behalf is checked against its `methods=` from 16.68.0
  (`handler.py: is_valid_http_method`), by the verb of the outer request:

  | Method used as | Desk sends | So never limit it to |
  |---|---|---|
  | Link field query (`set_query`; `desk/search.py`) | GET or QUERY | POST |
  | Tree nodes (`get_tree_nodes`; `desk/treeview.py`) | POST | GET |
  | Mapped document (`open_mapped_doc`; `model/mapper.py`) | POST | GET |

- Rate limits by IP rely on `frappe.local.request_ip`. From 16.68.0 `X-Forwarded-For` is read only when the
  connection comes from a local or private address (`utils/ip_network.py: get_client_ip`): behind a proxy that
  reaches Frappe from a public address, every visitor counts as that proxy. Never read the header yourself.
- Check access on the server, every time: `frappe.has_permission(doctype, ptype, doc,
  throw=True)` or read through `frappe.get_list` (permissions applied). Never trust a role check
  done in JavaScript.
- Never `ignore_permissions=True` on data the caller chose; when it is needed (system records),
  say why in a one-line comment.
- A `permission_query_conditions` hook may return a query-builder condition instead of an SQL string from 16.55.0
  (`database/query.py: get_permission_query_conditions`). Prefer it: values are escaped for you.
- Return plain dicts and lists; document them in `docs/api/<concern>.md`.

## hooks.py

- Every hook is a dotted path to a function in the app; keep `hooks.py` declarative.
- `required_apps` lists every app this one links to or imports from; the direction between apps
  is agreed first (the project's rules).
- Check each hook's behaviour in `apps/frappe/hooks.md` and Frappe's source before relying on it.
- After changing `hooks.py`: `bench --site <site> clear-cache` (and `migrate` if it adds
  fixtures or `after_migrate`).
