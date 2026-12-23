#!/usr/bin/env python3
"""List the `file: function` citations in frappe-claude that a Frappe checkout no longer has.

Usage: check_citations.py <frappe-claude folder> <apps/frappe folder>. Exits 1 when any is missing."""

import re
import subprocess
import sys
from pathlib import Path

CODE = re.compile(r"`([^`]+)`", re.S)
CITATION = re.compile(r"^([\w./-]+\.(?:py|js|ts|vue)):\s+(\w+)$")


def main(repo, frappe):
	files = subprocess.check_output(["git", "-C", frappe, "ls-files"], text=True).split("\n")
	texts, checked, missing = {}, 0, []
	for doc in sorted(p for d in ("rules", "skills", "agents") for p in Path(repo, d).rglob("*.md")):
		if "templates" in doc.parts:  # these cite the files of the app they are copied into
			continue
		text = doc.read_text()
		for code in CODE.finditer(text):
			# a citation may be wrapped over two lines
			if not (cited := CITATION.match(re.sub(r"\s+", " ", code[1]))):
				continue
			path, name = cited.groups()
			checked += 1
			homes = [f for f in files if f == path or f.endswith("/" + path)]
			for f in homes:
				texts.setdefault(f, Path(frappe, f).read_text(errors="replace"))
			if not any(re.search(rf"\b{name}\b", texts[f]) for f in homes):
				line = text.count("\n", 0, code.start()) + 1
				reason = "function not found" if homes else "no such file"
				missing.append(f"{doc.relative_to(repo)}:{line}  {path}: {name}  ({reason})")
	print(f"{checked} citations checked, {len(missing)} missing")
	print("\n".join(missing))
	return bool(missing)


if __name__ == "__main__":
	if len(sys.argv) != 3:
		sys.exit(__doc__)
	sys.exit(main(*sys.argv[1:]))
