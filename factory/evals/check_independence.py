#!/usr/bin/env python3
"""Fail when a Factory skill depends on a skill outside Factory.

A Factory skill may name another skill only if:
- the skill is in factory/skills, or
- the skill is an optional companion listed in COMPANIONS. A companion is
  public, its link is pinned to a commit, and every Factory skill that names
  one works without it.

The check finds skill names in three ways, and each works without neighbors,
so it still runs after Factory moves to its own repo:
- a link to a GitHub skill or playbook file. The URL must be a companion's.
- a slug in backticks after a verb such as "load", "follow", or "run", or
  before the word "skill". The slug must be a Factory skill or a companion.
- a slug in backticks or bold that names a skill in a neighboring plugin.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^\s*(```|~~~)")
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
NAMED = re.compile(rf"`({SLUG})`|\*\*({SLUG})\*\*")
VERB = re.compile(rf"\b(?:load|follow|use|run|apply|invoke|call|read|see|with)\s+(?:the\s+)?`({SLUG})`", re.IGNORECASE)
SKILL_WORD = re.compile(rf"`({SLUG})`\s+skill\b", re.IGNORECASE)
GITHUB_FILE = re.compile(r"\]\((https://github\.com/[^)\s]+/(?:skills|playbooks)/[^)\s]+\.md)\)")
PINNED = re.compile(r"^https://github\.com/[^/]+/[^/]+/blob/[0-9a-f]{40}/")

CURSOR = "https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053"
POCOCK = "https://github.com/mattpocock/skills/blob/f72828b1963140a33111a18bb3c4c64ebac305bc"

COMPANIONS = {
	"babysit": f"{CURSOR}/pstack/skills/poteto-mode/playbooks/babysit.md",
	"blast-radius": f"{CURSOR}/pstack/skills/blast-radius/SKILL.md",
	"create-verification-skill": f"{CURSOR}/pstack/skills/create-verification-skill/SKILL.md",
	"deslop": f"{CURSOR}/cursor-team-kit/skills/deslop/SKILL.md",
	"grilling": f"{POCOCK}/skills/productivity/grilling/SKILL.md",
	"maintain-verification-skill": f"{CURSOR}/pstack/skills/maintain-verification-skill/SKILL.md",
	"no-comments": f"{CURSOR}/pstack/skills/no-comments/SKILL.md",
	"technical-writing": f"{CURSOR}/pstack/skills/technical-writing/SKILL.md",
	"visual-parity": f"{CURSOR}/pstack/skills/poteto-mode/playbooks/visual-parity.md",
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
	allowed = own | set(COMPANIONS)
	neighbors = {
		path.parent.name
		for path in ROOT.parent.glob("*/skills/*/SKILL.md")
		if path.parents[2] != ROOT
	} - own
	companion_urls = set(COMPANIONS.values())
	problems: list[str] = []

	for name, url in sorted(COMPANIONS.items()):
		if not PINNED.match(url):
			problems.append(f"COMPANIONS[{name!r}] must be pinned to a 40-character commit SHA, not a branch.")

	for skill_md in sorted(ROOT.glob("skills/*/SKILL.md")):
		where = skill_md.relative_to(ROOT)
		text = prose(skill_md.read_text())
		for url in GITHUB_FILE.findall(text):
			if url not in companion_urls:
				problems.append(f"{where} links to {url}, which is not a pinned companion URL.")
		named = {m for m in VERB.findall(text) + SKILL_WORD.findall(text)}
		for name in sorted(named - allowed):
			problems.append(f"{where} depends on {name!r}, which is neither a Factory skill nor a companion.")
		for match in NAMED.finditer(text):
			name = match.group(1) or match.group(2)
			if name in neighbors and name not in allowed:
				problems.append(f"{where} depends on {name!r}, a skill from another plugin.")

	if problems:
		for problem in dict.fromkeys(problems):
			print(problem, file=sys.stderr)
		print("Move that skill into factory/skills, or add it to COMPANIONS with a pinned URL and make the step work without it.", file=sys.stderr)
		return 1
	print(f"{len(own)} Factory skills depend only on each other and on {len(COMPANIONS)} pinned optional companions.")
	return 0


if __name__ == "__main__":
	sys.exit(main())
