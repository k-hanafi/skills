#!/usr/bin/env python3
"""Fail when a Factory skill depends on a skill outside Factory.

A Factory skill may name another skill only if:
- the skill is in factory/skills, or
- the skill is an optional companion listed in COMPANIONS. A companion is
  public, and every Factory skill that names one works without it.

The check reads the skill names of every plugin next to factory/. After
Factory moves to its own repo, it has no neighbors and only checks that
named companions are on the list.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^\s*(```|~~~)")
NAMED = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)*)`|\*\*([a-z0-9]+(?:-[a-z0-9]+)*)\*\*")

COMPANIONS = {
	"deslop": "https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/deslop/SKILL.md",
	"grilling": "https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md",
	"no-comments": "https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md",
	"technical-writing": "https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md",
}


def prose(text: str) -> str:
	lines, fenced = [], False
	for line in text.split("\n"):
		if FENCE.match(line):
			fenced = not fenced
		elif not fenced:
			lines.append(line)
	return "\n".join(lines)


def main() -> int:
	own = {path.parent.name for path in ROOT.glob("skills/*/SKILL.md")}
	others = {
		path.parent.name
		for path in ROOT.parent.glob("*/skills/*/SKILL.md")
		if path.parents[2] != ROOT
	} - own

	failed = False
	for skill_md in sorted(ROOT.glob("skills/*/SKILL.md")):
		for match in NAMED.finditer(prose(skill_md.read_text())):
			name = match.group(1) or match.group(2)
			if name in others and name not in COMPANIONS:
				print(f"{skill_md.relative_to(ROOT)} depends on {name!r}, which is not a Factory skill.", file=sys.stderr)
				failed = True
	if failed:
		print("Move that skill into factory/skills, or add it to COMPANIONS and make the step work without it.", file=sys.stderr)
		return 1
	print(f"{len(own)} Factory skills depend only on each other and on {len(COMPANIONS)} optional companions.")
	return 0


if __name__ == "__main__":
	sys.exit(main())
