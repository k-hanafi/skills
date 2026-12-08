#!/usr/bin/env python3
"""Fail when Factory drops the one-PR-per-spec rule or the manifest format that the `factory-verification` check reads."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

REQUIRED = {
	"spec-factory/SKILL.md": {
		"the one-PR default": "one spec gets one pr",
		"the split dependency": "plan more than one pr only when a deploy-order dependency forces it",
		"the split decision card": "put the split on its own decision card",
		"the no-approval default": "without the user's approval on that card, the plan stays one pr.",
	},
	"build-factory/SKILL.md": {
		"the one PR rule": "open exactly one pr per spec.",
		"the approved split line": "`split: approved - <dependency>`",
		"the spec link": "its body links the notion spec.",
		"the manifest before done": "a feature pr is not done until `verify-factory` posts the manifest comment.",
		"the small change exemption": "a small change that `mode-factory` builds directly needs no spec link and no manifest.",
	},
	"verify-factory/SKILL.md": {
		"the head pin": "`head_sha` set to the pr head",
		"the manifest format": "(references/evidence-manifest.md)",
		"the single run": "verify once, against the single pr's preview.",
		"the split rows": "each pr's manifest carries only that pr's rows",
	},
	"verify-factory/references/evidence-manifest.md": {
		"the marker": "start that comment with the line `<!-- factory-evidence -->`.",
		"the json block": "fenced `json` code block",
		"the pending reason": "every row is `passed`, or `pending` with a `reason`",
		"the split fields": '"split_dependency"',
		"the one-PR rule": "one pr per spec.",
	},
	"ship-factory/SKILL.md": {
		"the check before merge-ready": "is not merge-ready until the repository's `factory-verification` check is green.",
		"the extra PR rule": "fails a second pr for a spec unless the spec lists an approved split",
		"the small change exemption": "a small change built directly needs no spec link and no manifest",
	},
	"mode-factory/SKILL.md": {
		"the small change needs no manifest": "a small change needs no spec link and no verification manifest",
		"the small change skips verify": "do not run end-to-end `verify-factory` runs for it.",
	},
}


def normalize(text: str) -> str:
	return text.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'").lower()


def main() -> int:
	errors = []
	for relative, rules in REQUIRED.items():
		path = SKILLS / relative
		if not path.is_file():
			errors.append(f"factory/skills/{relative} is missing.")
			continue
		text = normalize(path.read_text())
		for label, rule in rules.items():
			if rule not in text:
				errors.append(f"factory/skills/{relative} is missing {label}.")
	for error in errors:
		print(error, file=sys.stderr)
	if errors:
		return 1
	print("Factory keeps one PR per spec and the manifest format that factory-verification reads.")
	return 0


if __name__ == "__main__":
	sys.exit(main())
