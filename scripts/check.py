#!/usr/bin/env python3
"""Check every plugin and skill in this repo.

Usage:
	scripts/check.py               check the working tree
	scripts/check.py --base REF    also require a version bump for each plugin changed since the merge base with REF
	scripts/check.py --previous REF
	                               also require a version bump for each plugin changed between REF and HEAD
	                               (REF is the commit main pointed at before a push to main)
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK = re.compile(r"\]\(([^)\s#]+)")
CODE_PATH = re.compile(r"`((?:references|playbooks|scripts|assets|templates)/[^`\s<>]+)`")
FENCE = re.compile(r"^\s*(```|~~~)")
MARKETPLACES = [".claude-plugin/marketplace.json", ".cursor-plugin/marketplace.json", ".agents/plugins/marketplace.json"]

errors: list[str] = []


def fail(where: Path | str, message: str) -> None:
	errors.append(f"{where}: {message}")


def frontmatter(path: Path) -> tuple[dict[str, str], str]:
	text = path.read_text()
	if not text.startswith("---\n") or "\n---\n" not in text[3:]:
		fail(path.relative_to(ROOT), "SKILL.md must start with a --- frontmatter block")
		return {}, text
	end = text.index("\n---\n", 3)
	fields = {}
	for line in text[4:end].split("\n"):
		key, _, value = line.partition(":")
		value = value.strip()
		if value.startswith('"'):
			value = json.loads(value)
		fields[key.strip()] = value
	return fields, text[end + 5 :]


def prose(body: str) -> str:
	lines, fenced = [], False
	for line in body.split("\n"):
		if FENCE.match(line):
			fenced = not fenced
		elif not fenced:
			lines.append(line)
	return "\n".join(lines)


def check_skill(skill_md: Path, seen: dict[str, Path]) -> None:
	folder = skill_md.parent
	where = skill_md.relative_to(ROOT)
	fields, body = frontmatter(skill_md)
	name = fields.get("name", "")
	description = fields.get("description", "")
	if name != folder.name:
		fail(where, f"name {name!r} must equal the folder name {folder.name!r}")
	if not SLUG.match(name) or len(name) > 64:
		fail(where, "name must be lowercase letters, digits, and single hyphens, at most 64 characters")
	if not description:
		fail(where, "description is missing")
	if len(description) > 1024:
		fail(where, f"description is {len(description)} characters. The limit is 1024")
	if name in seen:
		fail(where, f"skill name {name!r} is also used by {seen[name].relative_to(ROOT)}")
	seen[name] = skill_md

	text = prose(body)
	targets = [t for t in LINK.findall(text) if "://" not in t and not t.startswith("mailto:")]
	targets += CODE_PATH.findall(text)
	for target in sorted(set(targets)):
		if not (folder / target).exists():
			fail(where, f"links to {target}, which does not exist in {folder.name}/")

	for extra in folder.rglob("*"):
		if "__" in extra.name:
			fail(extra.relative_to(ROOT), "use a real folder instead of a__b in the file name")


def plugin_dirs() -> list[Path]:
	return sorted(p for p in ROOT.iterdir() if (p / "plugin.json").is_file())


def source_path(entry: dict) -> str:
	source = entry["source"]
	return (source["path"] if isinstance(source, dict) else source).removeprefix("./")


def plugin_versions() -> dict[str, dict[str, str]]:
	found: dict[str, dict[str, str]] = {}
	for plugin in plugin_dirs():
		for manifest in ["plugin.json", ".claude-plugin/plugin.json"]:
			path = plugin / manifest
			if not path.is_file():
				continue
			data = json.loads(path.read_text())
			found.setdefault(plugin.name, {})[f"{plugin.name}/{manifest}"] = data["version"]
	for marketplace in MARKETPLACES:
		for entry in json.loads((ROOT / marketplace).read_text())["plugins"]:
			found.setdefault(entry["name"], {})[marketplace] = entry["version"]
			if source_path(entry) != entry["name"]:
				fail(marketplace, f"plugin {entry['name']!r} must point at ./{entry['name']}")
	return found


def check_versions() -> dict[str, str]:
	current = {}
	for plugin, places in plugin_versions().items():
		if not (ROOT / plugin / "plugin.json").is_file():
			fail(plugin, f"is listed in a marketplace but {plugin}/plugin.json does not exist")
			continue
		missing = {f"{plugin}/plugin.json", f"{plugin}/.claude-plugin/plugin.json", *MARKETPLACES} - set(places)
		for place in sorted(missing):
			fail(place, f"has no entry for plugin {plugin!r}")
		if len(set(places.values())) > 1:
			listed = ", ".join(f"{place}={version}" for place, version in sorted(places.items()))
			fail(plugin, f"versions differ: {listed}. Run scripts/bump.py to set them together")
		current[plugin] = places.get(f"{plugin}/plugin.json", "0.0.0")
	return current


def parse(version: str) -> tuple[int, ...]:
	return tuple(int(part) for part in version.split("."))


def check_bumps(base: str, current: dict[str, str], since_previous: bool = False) -> None:
	"""Fail when a plugin changed since base without a higher version.

	A pull request compares against the merge base with base, so only the
	pull request's own changes count. A push to main (since_previous) compares
	against base itself, the commit main pointed at before the push.
	"""
	shown = subprocess.run(
		["git", "show", f"{base}:.claude-plugin/marketplace.json"],
		cwd=ROOT, capture_output=True, text=True,
	)
	if shown.returncode != 0:
		if since_previous:
			print(f"{base} has no marketplace file, so no earlier main version to compare with.")
		return
	before_versions = {entry["name"]: entry["version"] for entry in json.loads(shown.stdout)["plugins"]}
	if since_previous:
		fork = subprocess.run(
			["git", "rev-parse", "--verify", f"{base}^{{commit}}"],
			cwd=ROOT, capture_output=True, text=True, check=True,
		).stdout.strip()
	else:
		fork = subprocess.run(
			["git", "merge-base", base, "HEAD"],
			cwd=ROOT, capture_output=True, text=True, check=True,
		).stdout.strip()
	for plugin in sorted(current):
		edited = subprocess.run(["git", "diff", "--quiet", fork, "--", plugin], cwd=ROOT).returncode != 0
		added = subprocess.run(
			["git", "ls-files", "--others", "--exclude-standard", "--", plugin],
			cwd=ROOT, capture_output=True, text=True, check=True,
		).stdout.strip() != ""
		changed = edited or added
		before = before_versions.get(plugin)
		if not changed or before is None:
			continue
		if parse(current[plugin]) <= parse(before):
			fail(plugin, f"changed since {base} but its version is still {current[plugin]}. Run scripts/bump.py {plugin}")


def main() -> int:
	parser = argparse.ArgumentParser()
	parser.add_argument("--base", help="git ref to compare plugin versions against (pull request base)")
	parser.add_argument(
		"--previous",
		help="the commit main pointed at before a push to main; require a version bump for each plugin changed since it",
	)
	args = parser.parse_args()

	seen: dict[str, Path] = {}
	for plugin in plugin_dirs():
		for skill_md in sorted(plugin.glob("skills/*/SKILL.md")):
			check_skill(skill_md, seen)
	current = check_versions()
	if args.base:
		check_bumps(args.base, current)
	if args.previous:
		check_bumps(args.previous, current, since_previous=True)

	for error in errors:
		print(error, file=sys.stderr)
	if errors:
		return 1
	print(f"{len(seen)} skills in {len(current)} plugins pass.")
	return 0


if __name__ == "__main__":
	sys.exit(main())
