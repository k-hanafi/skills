#!/usr/bin/env python3
"""Fail when Factory drops a decided rule of the interactive spec stage, the Verification plan, or the merge bar."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

SKILL_RULES = {
	"spec-factory": {
		"the learning goal": "the user wants to learn the decision space, not receive a finished design.",
		"the visual-first rule": "every spec is visual first.",
		"the draw-before-asking order": "ask what looks wrong before you present the first decision card",
		"the required visual spec": "**visual spec.** required in every spec.",
		"the decision card rule": "present each real decision as a decision card",
		"the batch limit": "one card at a time, or a small batch of up to three independent cards",
		"the research option": "ask you to research further",
		"the decision log": "**decision log.** one row per real decision",
		"the trivia rule": "decide trivia yourself",
		"the interactive verification rule": "present the verification options for each claim",
		"the user's picks": "write the verification plan from those picks",
		"the required plan": "**verification plan.** required in every spec.",
		"the approval gate": "a spec does not go to approval while a row lacks assertions, a negative control, or a review mode.",
		"the merge bar": "the approved plan is the merge bar",
		"the approval scope": "approval covers the decision log and the verification plan.",
	},
	"verify-factory": {
		"the plan as the bar": "the plan is the merge bar.",
		"the separate verifier": "a spec-first change is verified by a separate agent by default.",
		"the small-change tier": "may be verified by the builder in the same session",
		"the SHA stamp": "git rev-parse head",
		"the negative control": "run each row's negative control on the base commit.",
		"the manifest": "`evidence.json`",
		"the stale rule": "a push to the pr makes earlier evidence stale",
		"the watch rows": "keep the row at `awaiting acceptance` until the user accepts it",
		"verify never merges": "never merges.",
	},
	"build-factory": {
		"the feature PR manifest": "every feature pr must end with `verify-factory` attaching the verification manifest and logs to the pr",
		"the small change exemption": "a small change that `mode-factory` builds directly needs no spec link and no manifest.",
		"the plan as input": "its verification plan",
		"the visual spec as input": "its visual spec",
		"no weakened tests": "do not weaken a test, an assertion, or a fixture to make a row pass.",
	},
	"ship-factory": {
		"the manifest before merge-ready": "is merge-ready only when `verify-factory` has attached the verification manifest and logs for the current head",
		"the small change exemption": "a small change built directly needs no spec link and no manifest",
	},
	"mode-factory": {
		"the small change needs no manifest": "a small change needs no spec link and no verification manifest",
		"the default autonomy": "autonomy: human-merge",
		"the autonomy section": "`auto-merge-on-bar` is documented and off.",
		"the do-not-enable rule": "do not enable it.",
		"the merge bar": "the approved verification plan is the merge bar.",
		"the plan gate": "a spec with no approved verification plan is not approved",
		"the direct-build plan": "state a one-line verification plan in the pr",
		"the learning route": "the user asks to see the options, to learn the tradeoffs, or to choose the design.",
	},
}

REFERENCES = {
	"spec-factory/references/visual-spec.md": [
		"workflows and scenarios",
		"## a scenario board",
		"a failure, and how the user recovers",
		"## changes with no user workflow",
		"mark anything the user has not decided as open",
		"every claim about what a user sees or does has a scenario.",
	],
	"spec-factory/references/decision-card.md": [
		"options, simplest first",
		"how it works:",
		"tradeoffs:",
		"complexity and cost:",
		"locks in:",
		"recommendation:",
		"what would change my mind:",
		"your call:",
		"offer at least two options.",
		"explain the mechanism before the tradeoff.",
	],
	"spec-factory/references/verification-options.md": [
		"existing checks only",
		"scripted end-to-end run",
		"desktop run with screen recording",
		"live-environment check",
		"eval set",
		"what it proves",
		"what it does not prove",
		"fake-pass risk",
		"recommendation:",
		"your call:",
	],
	"spec-factory/references/evidence-kinds.md": [
		"negative control",
		"`auto`",
		"`watch`",
		"390x844",
		"api, mcp, or backend",
		"ui or design",
		"data or migration",
		"agent or model behavior",
		"refactor",
	],
	"verify-factory/references/evidence-manifest.md": [
		"pr artifacts plus one manifest comment",
		"`factory-evidence`",
		"not part of v1",
		"\"head_sha\"",
		"do not commit evidence to the pr branch.",
	],
	"mode-factory/references/autonomy.md": [
		"`human-merge`",
		"`auto-merge-on-bar`",
		"documented, off",
		"factory does not enable `auto-merge-on-bar`.",
		"guardrails to decide before turning it on",
	],
}


def normalize(text: str) -> str:
	return (
		text.replace("\u201c", '"')
		.replace("\u201d", '"')
		.replace("\u2018", "'")
		.replace("\u2019", "'")
		.lower()
	)


def read(path: Path, problems: list[str]) -> str:
	if not path.is_file():
		problems.append(f"{path.relative_to(ROOT)} is missing.")
		return ""
	return normalize(path.read_text())


def main() -> int:
	problems: list[str] = []

	for skill, rules in SKILL_RULES.items():
		path = SKILLS / skill / "SKILL.md"
		text = read(path, problems)
		for label, phrase in rules.items():
			if text and phrase not in text:
				problems.append(f"{path.relative_to(ROOT)} is missing {label}.")

	for relative, phrases in REFERENCES.items():
		path = SKILLS / relative
		text = read(path, problems)
		for phrase in phrases:
			if text and phrase not in text:
				problems.append(f"{path.relative_to(ROOT)} is missing {phrase!r}.")

	spec_kinds = SKILLS / "spec-factory/references/evidence-kinds.md"
	verify_kinds = SKILLS / "verify-factory/references/evidence-kinds.md"
	if spec_kinds.is_file() and verify_kinds.is_file() and spec_kinds.read_text() != verify_kinds.read_text():
		problems.append("The two evidence-kinds.md copies differ. Copy one over the other.")

	for problem in problems:
		print(problem, file=sys.stderr)
	if problems:
		return 1
	print("Spec, Verify, Build, Ship, and Mode keep the decision-card, Verification plan, and merge-bar rules.")
	return 0


if __name__ == "__main__":
	sys.exit(main())
