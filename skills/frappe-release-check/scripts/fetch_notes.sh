#!/usr/bin/env bash
# Save the notes of every stable Frappe release after <from>, up to <to>, one file each.
# Usage: fetch_notes.sh <from> <to> <output folder>      (versions like 16.68.0; needs gh)
set -euo pipefail

[ $# -eq 3 ] || { sed -n '2,3p' "$0" >&2; exit 2; }
from="${1#v}" to="${2#v}" out="$3"
mkdir -p "$out"

# the newest 500 releases, over every major version; pages are fetched together
releases="$(seq 5 | xargs -P 5 -I{} gh api 'repos/frappe/frappe/releases?per_page=100&page={}' \
	--jq '.[] | select(.draft or .prerelease | not) | .tag_name')"
for v in "$from" "$to"; do
	grep -qxF "v$v" <<<"$releases" || { echo "Stopped: v$v is not among the newest 500 releases" >&2; exit 1; }
done
versions="$(sed -n 's/^v\([0-9]*\.[0-9]*\.[0-9]*\)$/\1/p' <<<"$releases" | sort -uV |
	while read -r v; do
		[ "$v" != "$from" ] || continue
		[ "$(printf '%s\n' "$from" "$v" | sort -V | head -1)" = "$from" ] || continue
		[ "$(printf '%s\n' "$v" "$to" | sort -V | tail -1)" = "$to" ] || continue
		echo "$v"
	done)"
[ -n "$versions" ] || { echo "No releases after $from up to $to"; exit 0; }

export out
xargs -P 6 -I{} sh -c 'gh release view "v$1" -R frappe/frappe --json body -q .body > "$out/$1.md"' _ {} <<<"$versions"

while read -r v; do
	printf '%-10s %6s bytes  %s\n' "$v" "$(wc -c <"$out/$v.md")" "$out/$v.md"
done <<<"$versions"
