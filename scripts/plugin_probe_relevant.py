#!/usr/bin/env python3
"""Decide whether the plugin install probe should run for this workflow event.

The workflow calls this on every pull request and on every push to main. It
writes these outputs to `$GITHUB_OUTPUT` when that file is set:

	run      true when a plugin folder changed
	plugins  the changed plugin names, separated by commas
	ref      the ref that `claude plugin marketplace add` can pin: the full
	         40-character head commit SHA
	reason   one sentence saying why

It exits 1 only when the diff cannot be read. A skip is `run=false` and exit 0.
A pull request compares its base with its head. A push to main compares the
commit before the push with the pushed commit. A manual run tests every plugin
at the commit the workflow checked out.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHA = re.compile(r"^[0-9a-f]{40}$")
ZERO = "0" * 40


def plugin_names() -> list[str]:
	return sorted(p.name for p in ROOT.iterdir() if (p / "plugin.json").is_file())


def emit(run: bool, plugins: list[str], ref: str, reason: str) -> None:
	reason = " ".join(reason.split())
	print(f"plugin install probe: {'true' if run else 'false'}. {reason}")
	print(f"plugins: {','.join(plugins)}  ref: {ref}")
	path = os.environ.get("GITHUB_OUTPUT")
	if not path:
		return
	with open(path, "a", encoding="utf-8") as handle:
		handle.write(f"run={'true' if run else 'false'}\n")
		handle.write(f"plugins={','.join(plugins)}\n")
		handle.write(f"ref={ref}\n")
		handle.write(f"reason={reason}\n")


def git(*args: str) -> str:
	done = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
	if done.returncode != 0:
		raise RuntimeError(done.stderr.strip() or f"git {' '.join(args)} failed")
	return done.stdout


def changed_plugins(base: str, head: str, three_dot: bool) -> list[str]:
	names = plugin_names()
	spec = f"{base}...{head}" if three_dot else f"{base}..{head}"
	changed = [line for line in git("diff", "--name-only", spec).splitlines() if line]
	hit = {path.split("/")[0] for path in changed}
	return [name for name in names if name in hit]


def main() -> int:
	event = os.environ.get("EVENT_NAME", "")
	all_plugins = plugin_names()

	if event == "workflow_dispatch":
		head = git("rev-parse", "HEAD").strip()
		emit(True, all_plugins, head, "Started by hand from the Actions tab. Every plugin is tested.")
		return 0

	if event == "pull_request":
		base = os.environ.get("BASE_SHA", "")
		head = os.environ.get("HEAD_SHA", "")
		three_dot = True
		label = "pull request"
	elif event == "push":
		base = os.environ.get("BEFORE_SHA", "")
		head = os.environ.get("AFTER_SHA", "") or git("rev-parse", "HEAD").strip()
		three_dot = False
		label = "push to main"
	else:
		emit(False, [], "", f"The event {event!r} does not run the plugin install probe.")
		return 0

	if not SHA.fullmatch(head):
		print(f"The {label} head SHA is missing.", file=sys.stderr)
		return 1
	if not SHA.fullmatch(base) or base == ZERO:
		# A new branch or a force push has no usable "before" commit. Test everything.
		emit(True, all_plugins, head, f"The {label} has no earlier commit to compare with. Every plugin is tested.")
		return 0

	try:
		plugins = changed_plugins(base, head, three_dot)
	except RuntimeError as error:
		print(str(error), file=sys.stderr)
		return 1

	folders = " or ".join(f"{name}/**" for name in all_plugins)
	if plugins:
		emit(True, plugins, head, f"The {label} changes {', '.join(plugins)}.")
	else:
		emit(False, [], head, f"The {label} changes no file under {folders}. The plugin install probe did not run.")
	return 0


if __name__ == "__main__":
	sys.exit(main())
