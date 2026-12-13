#!/usr/bin/env bash
# Link this repo's rules, skills, agents and hooks into ~/.claude, and register the hooks in
# settings.json. Safe to run again; never overwrites a real file or folder, it stops and names it
# instead.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
home="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
mkdir -p "$home/rules" "$home/skills" "$home/agents" "$home/hooks"

link() {
	local target="$1" path="$2"
	if [ -e "$path" ] && [ ! -L "$path" ]; then
		echo "Stopped: $path already exists and is not a link. Move it away and run again." >&2
		exit 1
	fi
	ln -sfn "$target" "$path"
	echo "linked $path"
}

link "$repo/rules" "$home/rules/frappe"
for skill in "$repo"/skills/*/; do
	link "${skill%/}" "$home/skills/$(basename "$skill")"
done
for agent in "$repo"/agents/*.md; do
	link "$agent" "$home/agents/$(basename "$agent")"
done
for hook in "$repo"/hooks/*.py; do
	link "$hook" "$home/hooks/$(basename "$hook")"
done

# register each hook in settings.json once (event, matcher, script); other settings are kept
python3 - "$home/settings.json" "$home/hooks" <<'EOF'
import json, os, sys

settings_path, hooks_dir = sys.argv[1], sys.argv[2]
HOOKS = [("PreToolUse", "Bash", "block-app-shell-edits.py", "Checking for shell edits under apps/")]

try:
	with open(settings_path) as f:
		settings = json.load(f)
except FileNotFoundError:
	settings = {}
except json.JSONDecodeError as e:
	sys.exit(f"Stopped: {settings_path} is not valid JSON ({e}). Fix it and run again.")

changed = False
for event, matcher, script, status in HOOKS:
	entries = settings.setdefault("hooks", {}).setdefault(event, [])
	if any(script in h.get("command", "") for e in entries for h in e.get("hooks", [])):
		continue
	command = f'python3 "{os.path.join(hooks_dir, script)}"'
	entries.append({"matcher": matcher, "hooks": [{"type": "command", "command": command, "timeout": 10, "statusMessage": status}]})
	changed = True
	print(f"registered {script} ({event}, {matcher}) in {settings_path}")

if changed:
	with open(settings_path, "w") as f:
		json.dump(settings, f, indent=2, ensure_ascii=False)
		f.write("\n")
EOF

# remove links to skills, agents or hooks this repo no longer has
for path in "$home"/skills/* "$home"/agents/* "$home"/hooks/*; do
	if [ -L "$path" ] && [ ! -e "$path" ] && [[ "$(readlink "$path")" == "$repo"/* ]]; then
		rm "$path"
		echo "removed stale link $path"
	fi
done
