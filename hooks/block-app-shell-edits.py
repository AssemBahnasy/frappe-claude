#!/usr/bin/env python3
"""PreToolUse hook on Bash: refuse in-place shell edits (sed -i, perl -i, awk -i inplace) of files
in a bench's apps/, so changes go through Read/Edit and the path rules load (rules/workflow.md).

A bench is any folder holding both `sites/` and `apps/frappe`. Installed by install.sh."""

import glob
import json
import os
import shlex
import sys

SEPARATORS = {";", "|", "||", "&", "&&", "(", ")", "\n"}
REASON = (
	"In-place shell edits of files in a bench's apps/ are blocked (frappe-claude rules/workflow.md). "
	"Open the file with Read and change it with Edit or Write, so the path rules (python.md, "
	"doctypes.md, ...) load."
)


def segments(command):
	lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
	lexer.whitespace_split = True
	current = []
	for token in lexer:
		if token in SEPARATORS:
			if current:
				yield current
			current = []
		else:
			current.append(token)
	if current:
		yield current


def edits_in_place(tokens):
	for i, token in enumerate(tokens):
		name = os.path.basename(token)
		rest = tokens[i + 1 :]
		short_i = any(t.startswith("-") and not t.startswith("--") and "i" in t for t in rest)
		if name in ("sed", "gsed") and (short_i or any(t.startswith("--in-place") for t in rest)):
			return True
		if name == "perl" and short_i:
			return True
		if name in ("awk", "gawk") and any(t in ("inplace", "--include=inplace") for t in rest):
			return True
	return False


def in_bench_apps(path):
	"""Whether `path` lies in the apps/ folder of a bench."""
	path = os.path.abspath(path)
	parent = os.path.dirname(path)
	while parent != path:
		apps = os.path.join(parent, "apps")
		if (path == apps or path.startswith(apps + os.sep)) and os.path.isdir(
			os.path.join(apps, "frappe")
		) and os.path.isdir(os.path.join(parent, "sites")):
			return True
		path, parent = parent, os.path.dirname(parent)
	return False


def tokens_with_dirs(parts, cwd):
	"""Each token with the folder it is read from, following `cd` through the command."""
	for part in parts:
		if part[0] == "cd" and len(part) > 1:
			cwd = os.path.join(cwd, os.path.expanduser(part[1]))
		for token in part:
			yield token, cwd


def touches_apps(pairs):
	for token, cwd in pairs:
		if token.startswith("-"):
			continue
		expanded = os.path.expanduser(token)
		if os.path.isabs(expanded):
			if in_bench_apps(expanded):
				return True
		elif any(in_bench_apps(match) for match in glob.glob(os.path.join(cwd, expanded))):
			return True
	return False


def main():
	data = json.load(sys.stdin)
	command = (data.get("tool_input") or {}).get("command") or ""
	cwd = os.path.expanduser(data.get("cwd") or os.getcwd())
	try:
		parts = list(segments(command))
	except ValueError:
		parts = [command.split()]

	# Paths anywhere in the command count: `grep -l … apps/x | xargs sed -i` splits them.
	if any(edits_in_place(p) for p in parts) and touches_apps(tokens_with_dirs(parts, cwd)):
		decision = {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": REASON}
		print(json.dumps({"hookSpecificOutput": decision}))


main()
