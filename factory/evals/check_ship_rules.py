#!/usr/bin/env python3
"""Fail when ship-factory drops a decided Ship rule."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SHIP_FACTORY = ROOT / "skills" / "ship-factory" / "SKILL.md"

RULES = {
	"the production release rule for ship it": (
		'an explicit "ship it" authorizes factory to merge and release the change to production '
		"once required checks pass, verify meets the approved criteria, and blast radius supports releasing the change."
	),
	"the default remote-branch cleanup rule": (
		"factory deletes the merged task's remote branch by default when it is safe to remove."
	),
	"the human-merge rule": (
		"without an explicit go-ahead from the user for that pr, factory does not merge, whatever the plan shows."
	),
	"the autonomy-off rule": (
		"`auto-merge-on-bar` is not enabled, so ignore a request for it and say so."
	),
	"the merge-commit rule": (
		"factory merges with a merge commit, so every commit of the pr lands on the target. "
		"factory does not squash or rebase the pr at merge."
	),
}


def normalize(text: str) -> str:
	return (
		text.replace("“", '"')
		.replace("”", '"')
		.replace("‘", "'")
		.replace("’", "'")
		.lower()
	)


def main() -> int:
	relative = SHIP_FACTORY.relative_to(ROOT)
	if not SHIP_FACTORY.is_file():
		print(f"{relative} is missing.", file=sys.stderr)
		return 1
	text = normalize(SHIP_FACTORY.read_text())
	missing = [label for label, rule in RULES.items() if rule not in text]
	for label in missing:
		print(f"{relative} is missing {label}.", file=sys.stderr)
	if missing:
		return 1
	print(f"{relative} has every Ship rule.")
	return 0


if __name__ == "__main__":
	sys.exit(main())
