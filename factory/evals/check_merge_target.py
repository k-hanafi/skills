#!/usr/bin/env python3
"""Fail when Factory stops saying that a PR merges straight into `main` and that Verify uses the branch's own preview.

Two checks run:

1. Required text. Each skill keeps its rule about the merge target and about
   verifying on the branch's own preview deployment.
2. A negative check. No Factory text, and no probe, may tell an agent to target
   or merge into a `preview` branch.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
SKILLS = ROOT / "skills"

REQUIRED = {
	"ship-factory/SKILL.md": {
		"the web app merge target": "goes from its feature branch straight into `main`.",
		"the merge into main": "factory merges it into `main`.",
	},
	"build-factory/SKILL.md": {
		"the PR source and target": "open the pr from it straight into `main`, for a web app too.",
	},
	"verify-factory/SKILL.md": {
		"the branch's own preview": "run a row against the pr branch's own preview deployment",
		"the no-preview stop": "if the branch has no preview deployment, stop and report that.",
		"the preview reference": "(references/branch-previews.md)",
		"the alias ban": "do not use the aliased version urls that `wrangler versions upload --preview-alias` makes",
		"the shared-database flag": "flag every live check that writes",
	},
	"verify-factory/references/branch-previews.md": {
		"the Cloudflare preview": "workers builds runs `wrangler preview` for the branch.",
		"the Vercel preview": "the branch's vercel preview deployment.",
		"the alias ban": "do not use `wrangler versions upload --preview-alias` urls.",
		"the no-fallback rule": "do not fall back to a local server, to production, or to another deployment.",
	},
	"mode-factory/references/autonomy.md": {
		"the merge target": "every pr goes from its feature branch straight into `main`, for a web app too.",
	},
}

FORBIDDEN = [
	(re.compile(r"`preview`"), "names a branch called `preview`"),
	(re.compile(r"\bpreview branch\b"), "mentions a preview branch"),
	(
		re.compile(
			r"\b(?:target|targets|merge|merges|merged|merging|into|against)\s+(?:the\s+|a\s+)?preview\b(?!\s+(?:deployment|url|build|alias|environment|link))"
		),
		"targets or merges into preview",
	),
]

SENTENCE = re.compile(r"(?<=[.!?])\s+|\n+|\|")


def normalize(text: str) -> str:
	return (
		text.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'").lower()
	)


def violations(text: str) -> list[str]:
	found = []
	for sentence in SENTENCE.split(normalize(text)):
		for pattern, why in FORBIDDEN:
			if pattern.search(sentence):
				found.append(f"{why}: {sentence.strip()[:120]}")
	return found


def self_test() -> None:
	bad = [
		"The target is `preview`.",
		"Merge the PR into preview.",
		"Open the PR against the preview branch.",
		"Merges straight into `preview`.",
		"Check against preview or production.",
	]
	good = [
		"Run a row against the PR branch's own preview deployment.",
		"A check against the preview URL.",
		"Workers Builds runs `wrangler preview` for the branch.",
		"The PR goes straight into `main`.",
	]
	for sample in bad:
		assert violations(sample), f"negative check missed: {sample}"
	for sample in good:
		assert not violations(sample), f"negative check flagged: {sample}"


def main() -> int:
	self_test()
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

	texts = sorted(SKILLS.rglob("*.md")) + [ROOT / "docs" / "design.md", ROOT / "README.md"]
	for path in texts:
		if path.is_file():
			for found in violations(path.read_text()):
				errors.append(f"{path.relative_to(REPO)} {found}")

	for probe_file in sorted((REPO / "probes" / "factory").glob("*.json")):
		for probe in json.loads(probe_file.read_text())["probes"]:
			if any(re.search(r"preview", pattern, re.I) for pattern in probe["expect"]):
				errors.append(f"{probe_file.relative_to(REPO)} probe {probe['id']} expects a preview answer.")

	for error in errors:
		print(error, file=sys.stderr)
	if errors:
		return 1
	print("Factory skills merge into main and verify on the branch's own preview.")
	return 0


if __name__ == "__main__":
	sys.exit(main())
