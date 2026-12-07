#!/usr/bin/env python3
"""Decide whether the routing eval should run for this workflow event.

The workflow calls this on every pull request and on a manual run. It writes
`run` and `reason` to `$GITHUB_OUTPUT` when that file is set. It exits 1 only
when a pull request diff cannot be read. A skip is `run=false` and exit 0.

A pull request runs the eval when a file under factory/skills/mode-factory/
changed, or when the description in a factory/skills/<name>/SKILL.md
frontmatter differs from the base. Adding the label run-routing-eval runs it.
Any other label does not. A manual run always does.
"""

import json
import os
import re
import subprocess
import sys

SHA = re.compile(r"^[0-9a-f]{40}$")
LABEL = "run-routing-eval"


def emit(run: bool, reason: str) -> None:
	reason = " ".join(reason.split())
	print(f"routing eval: {'true' if run else 'false'}. {reason}")
	path = os.environ.get("GITHUB_OUTPUT")
	if not path:
		return
	with open(path, "a", encoding="utf-8") as handle:
		handle.write(f"run={'true' if run else 'false'}\n")
		handle.write(f"reason={reason}\n")


def description_of(text: str | None) -> str:
	if not text or not text.startswith("---\n") or "\n---\n" not in text[3:]:
		return ""
	end = text.index("\n---\n", 3)
	for line in text[4:end].split("\n"):
		key, _, value = line.partition(":")
		if key.strip() != "description":
			continue
		value = value.strip()
		if value.startswith('"'):
			try:
				value = json.loads(value)
			except json.JSONDecodeError:
				return ""
		return value if isinstance(value, str) else ""
	return ""


def is_mode_factory(path: str) -> bool:
	return path == "factory/skills/mode-factory" or path.startswith("factory/skills/mode-factory/")


def is_skill_md(path: str) -> bool:
	parts = path.split("/")
	return (
		len(parts) == 4
		and parts[0] == "factory"
		and parts[1] == "skills"
		and parts[3] == "SKILL.md"
		and parts[2] not in ("", ".", "..")
	)


def file_at(rev: str, path: str) -> str | None:
	done = subprocess.run(
		["git", "show", f"{rev}:{path}"],
		capture_output=True,
		text=True,
	)
	if done.returncode != 0:
		return None
	return done.stdout


def changed_paths(base: str, head: str) -> list[str]:
	done = subprocess.run(
		["git", "diff", "--name-only", f"{base}...{head}"],
		capture_output=True,
		text=True,
	)
	if done.returncode != 0:
		detail = done.stderr.strip() or "git diff failed"
		raise RuntimeError(detail)
	return [line for line in done.stdout.splitlines() if line]


def description_changed(base: str, head: str, path: str) -> bool:
	return description_of(file_at(base, path)) != description_of(file_at(head, path))


def main() -> int:
	event = os.environ.get("EVENT_NAME", "")
	action = os.environ.get("EVENT_ACTION", "")
	label = os.environ.get("LABEL_NAME", "")

	if event == "workflow_dispatch":
		emit(True, "Started by hand from the Actions tab.")
		return 0
	if event == "pull_request" and action == "labeled":
		if label == LABEL:
			emit(True, "The pull request was labeled run-routing-eval.")
			return 0
		emit(False, "The label is not run-routing-eval, so the routing eval did not run.")
		return 0
	if event != "pull_request":
		emit(False, "This event does not run the routing eval.")
		return 0

	base = os.environ.get("BASE_SHA", "")
	head = os.environ.get("HEAD_SHA", "")
	if not SHA.fullmatch(base) or not SHA.fullmatch(head):
		print("The pull request base or head SHA is missing.", file=sys.stderr)
		return 1
	try:
		changed = changed_paths(base, head)
	except RuntimeError as error:
		print(str(error), file=sys.stderr)
		return 1

	if any(is_mode_factory(path) for path in changed):
		emit(True, "A file under factory/skills/mode-factory changed.")
		return 0
	if any(is_skill_md(path) and description_changed(base, head, path) for path in changed):
		emit(True, "A description in factory/skills/*/SKILL.md changed.")
		return 0
	emit(
		False,
		"No file under factory/skills/mode-factory changed, and no skill description changed. The routing eval did not run.",
	)
	return 0


if __name__ == "__main__":
	sys.exit(main())
