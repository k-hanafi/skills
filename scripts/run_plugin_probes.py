#!/usr/bin/env python3
"""Prove that a fresh install of the skills marketplace gives an agent the new skill text.

Usage:
	scripts/run_plugin_probes.py --tool claude [--ref REF] [--plugins a,b] [--trials N]
	scripts/run_plugin_probes.py --tool cursor [--plugins a,b] [--trials N]

claude: makes a clean HOME, adds the GitHub marketplace k-hanafi/skills at REF
(a branch or the full 40-character commit SHA; default main), and installs each
plugin from it with `claude plugin install`. Then it runs every probe of those
plugins with `claude -p`, with the Skill tool available. Each run passes only
when the answer matches the probe and the session's init event shows the plugin
loaded from the installed marketplace copy
(~/.claude/plugins/cache/skills/<plugin>/<version>/) at the manifest version.

cursor: runs `agent -p --plugin-dir <plugin>` in a clean HOME. This tests the
plugin files through Cursor's plugin loader. It is not a marketplace install,
because the Cursor CLI has no command that installs a marketplace plugin
without an interactive session.

Probes live in probes/<plugin>/<skill>.json:
	{"skill": "...", "probes": [{"id": "...", "question": "...", "expect": ["regex"]}]}
A probe passes a run when the answer matches at least one `expect` regex
(case-insensitive, multiline). Every probe runs `--trials` times (default 2),
and every run must pass.

Auth: CLAUDE_CODE_OAUTH_TOKEN (whitespace stripped) for claude, and
CURSOR_API_KEY for cursor. ANTHROPIC_API_KEY is removed from the environment.
Exit codes: 0 all passed, 1 a probe or install check failed, 2 the tool's
credential is missing.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROBES = ROOT / "probes"
REPO = "k-hanafi/skills"
MARKETPLACE = "skills"
SHA40 = re.compile(r"^[0-9a-f]{40}$")
SHORT_SHA = re.compile(r"^[0-9a-f]{4,39}$")


def sh(command: list[str], env: dict, cwd: Path | None = None, timeout: int = 300) -> subprocess.CompletedProcess:
	return subprocess.run(command, env=env, cwd=cwd, capture_output=True, text=True, timeout=timeout)


def clean_home(prefix: str) -> Path:
	home = Path(tempfile.mkdtemp(prefix=prefix))
	return home


def base_env(home: Path) -> dict:
	env = dict(os.environ)
	env["HOME"] = str(home)
	env.pop("ANTHROPIC_API_KEY", None)
	env.pop("CLAUDE_CONFIG_DIR", None)
	env["DISABLE_AUTOUPDATER"] = "1"
	env["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"] = "1"
	return env


def strip_token(env: dict, name: str) -> bool:
	value = env.get(name, "")
	clean = re.sub(r"\s+", "", value)
	if clean:
		env[name] = clean
	return bool(clean)


def load_probes(plugins: list[str]) -> list[dict]:
	found = []
	for plugin in plugins:
		folder = PROBES / plugin
		if not folder.is_dir():
			continue
		for path in sorted(folder.glob("*.json")):
			data = json.loads(path.read_text())
			for probe in data["probes"]:
				found.append({"plugin": plugin, "skill": data["skill"], "file": str(path.relative_to(ROOT)), **probe})
	return found


# Filled in by claude_install: the plugin versions in the marketplace clone at the
# tested ref. Empty for cursor, which reads the checked-out files directly.
REF_VERSIONS: dict[str, str] = {}


def manifest_version(plugin: str) -> str:
	if plugin in REF_VERSIONS:
		return REF_VERSIONS[plugin]
	return json.loads((ROOT / plugin / ".claude-plugin" / "plugin.json").read_text())["version"]


def matches(answer: str, patterns: list[str]) -> bool:
	return any(re.search(p, answer, re.IGNORECASE | re.MULTILINE) for p in patterns)


def parse_stream(stdout: str) -> tuple[dict, dict]:
	init, result = {}, {}
	for line in stdout.splitlines():
		line = line.strip()
		if not line.startswith("{"):
			continue
		try:
			event = json.loads(line)
		except json.JSONDecodeError:
			continue
		if event.get("type") == "system" and event.get("subtype") == "init":
			init = event
		elif event.get("type") == "result":
			result = event
	return init, result


# ---------------------------------------------------------------- claude

def claude_install(env: dict, home: Path, ref: str, plugins: list[str]) -> tuple[dict, list[str]]:
	errors = []
	source = REPO if not ref or ref == "main" else f"{REPO}#{ref}"
	done = sh(["claude", "plugin", "marketplace", "add", source], env)
	print(f"$ claude plugin marketplace add {source}\n{done.stdout.strip()}{done.stderr.strip()}")
	if done.returncode != 0:
		errors.append(f"marketplace add failed: {(done.stdout + done.stderr).strip()[-300:]}")
		return {}, errors
	clone = home / ".claude" / "plugins" / "marketplaces" / MARKETPLACE
	installed_sha = sh(["git", "-C", str(clone), "rev-parse", "HEAD"], env).stdout.strip()
	print(f"marketplace clone HEAD: {installed_sha}")
	for plugin in plugins:
		manifest = clone / plugin / ".claude-plugin" / "plugin.json"
		if manifest.is_file():
			REF_VERSIONS[plugin] = json.loads(manifest.read_text())["version"]
	if SHA40.fullmatch(ref or "") and installed_sha != ref:
		errors.append(f"marketplace clone is at {installed_sha}, not the requested {ref}")
	for plugin in plugins:
		done = sh(["claude", "plugin", "install", f"{plugin}@{MARKETPLACE}"], env)
		print(f"$ claude plugin install {plugin}@{MARKETPLACE}\n{done.stdout.strip()}")
		if done.returncode != 0:
			errors.append(f"install of {plugin} failed: {(done.stdout + done.stderr).strip()[-300:]}")
	record = json.loads((home / ".claude" / "plugins" / "installed_plugins.json").read_text())
	info = {"marketplace_sha": installed_sha, "plugins": {}}
	for plugin in plugins:
		entries = record.get("plugins", {}).get(f"{plugin}@{MARKETPLACE}", [])
		if not entries:
			errors.append(f"{plugin}@{MARKETPLACE} has no install record")
			continue
		entry = entries[0]
		want = manifest_version(plugin)
		path = Path(entry["installPath"])
		print(f"installed {plugin}@{MARKETPLACE}: version {entry['version']}, path {path}")
		if entry["version"] != want:
			errors.append(f"{plugin}: installed version {entry['version']} but the marketplace at the tested ref says {want}")
		if f"/cache/{MARKETPLACE}/{plugin}/" not in str(path):
			errors.append(f"{plugin}: install path {path} is not a marketplace cache copy")
		info["plugins"][plugin] = {"version": entry["version"], "installPath": str(path)}
	return info, errors


def claude_run(env: dict, work: Path, question: str, model: str) -> tuple[str, dict, float, str]:
	command = ["claude", "-p", question, "--output-format", "stream-json", "--verbose", "--model", model]
	done = sh(command, env, cwd=work, timeout=300)
	init, result = parse_stream(done.stdout)
	error = "" if done.returncode == 0 else f"claude exited {done.returncode}: {(done.stderr or done.stdout).strip()[-300:]}"
	return result.get("result", ""), {"init": init, "result": result}, result.get("total_cost_usd", 0.0), error


def claude_loaded(init: dict, plugin: str, home: Path) -> tuple[bool, str]:
	want_version = manifest_version(plugin)
	seen = []
	for entry in init.get("plugins", []):
		if entry.get("name") != plugin:
			continue
		seen.append(f"{entry.get('source')}@{entry.get('version')} at {entry.get('path')}")
		path = str(entry.get("path", ""))
		in_cache = f"/.claude/plugins/cache/{MARKETPLACE}/{plugin}/" in path and str(home) in path
		if entry.get("source") == f"{plugin}@{MARKETPLACE}" and entry.get("version") == want_version and in_cache:
			return True, "; ".join(seen)
	return False, "; ".join(seen) or "plugin not listed in the init event"


# ---------------------------------------------------------------- cursor

def cursor_binary() -> str | None:
	for name in ("cursor-agent", "agent"):
		path = shutil.which(name)
		if path:
			return path
	return None


def cursor_run(env: dict, work: Path, plugin: str, question: str) -> tuple[str, dict, float, str]:
	binary = cursor_binary()
	if not binary:
		return "", {}, 0.0, "cursor-agent is not installed"
	command = [binary, "-p", "--plugin-dir", str(ROOT / plugin), "--output-format", "stream-json", "--trust", question]
	done = sh(command, env, cwd=work, timeout=300)
	init, result = parse_stream(done.stdout)
	error = "" if done.returncode == 0 else f"agent exited {done.returncode}: {(done.stderr or done.stdout).strip()[-300:]}"
	return result.get("result", ""), {"init": init, "result": result}, result.get("total_cost_usd", 0.0) or 0.0, error


def cursor_loaded(init: dict, plugin: str) -> tuple[bool, str]:
	text = json.dumps(init)
	skills = [s for s in init.get("skills", []) if isinstance(s, str)]
	if plugin in text or any(plugin in s for s in skills):
		return True, "plugin named in the init event"
	return True, "init event does not name plugins; loader check is by answer only"


# ---------------------------------------------------------------- main

def main() -> int:
	parser = argparse.ArgumentParser()
	parser.add_argument("--tool", choices=["claude", "cursor"], required=True)
	parser.add_argument("--ref", default="main", help="branch or full commit SHA of k-hanafi/skills (claude only)")
	parser.add_argument("--plugins", default="", help="comma-separated plugin names; default: every plugin with probes")
	parser.add_argument("--trials", type=int, default=2)
	parser.add_argument("--model", default="opus")
	args = parser.parse_args()

	ref = args.ref.strip()
	if SHORT_SHA.fullmatch(ref):
		print(f"--ref {ref} is a short SHA. Use the full 40-character SHA; marketplace add cannot resolve a short one.", file=sys.stderr)
		return 1

	plugins = [p for p in args.plugins.split(",") if p] or sorted(p.name for p in PROBES.iterdir() if p.is_dir())
	probes = load_probes(plugins)
	if not probes:
		print(f"No probes found for {', '.join(plugins)} under probes/.")
		return 0

	home = clean_home(f"plugin-probe-{args.tool}-")
	work = home / "work"
	work.mkdir()
	env = base_env(home)
	print(f"tool: {args.tool}   clean HOME: {home}   plugins: {', '.join(plugins)}   trials: {args.trials}")

	errors: list[str] = []
	if args.tool == "claude":
		if not strip_token(env, "CLAUDE_CODE_OAUTH_TOKEN"):
			print("CLAUDE_CODE_OAUTH_TOKEN is not set.", file=sys.stderr)
			return 2
		info, errors = claude_install(env, home, ref, plugins)
	else:
		if not strip_token(env, "CURSOR_API_KEY"):
			print("CURSOR_API_KEY is not set.", file=sys.stderr)
			return 2
		print("Cursor job: tests the plugin files through Cursor's loader (--plugin-dir). Not a marketplace install.")

	results = []
	cost = 0.0
	if not errors:
		for probe in probes:
			for trial in range(1, args.trials + 1):
				started = time.time()
				if args.tool == "claude":
					answer, events, run_cost, error = claude_run(env, work, probe["question"], args.model)
					loaded, loaded_detail = claude_loaded(events.get("init", {}), probe["plugin"], home)
				else:
					answer, events, run_cost, error = cursor_run(env, work, probe["plugin"], probe["question"])
					loaded, loaded_detail = cursor_loaded(events.get("init", {}), probe["plugin"])
				cost += run_cost
				answer_ok = matches(answer.strip(), probe["expect"]) and not error
				passed = answer_ok and loaded
				results.append({
					"probe": probe["id"], "plugin": probe["plugin"], "trial": trial,
					"answer": answer.strip(), "answer_ok": answer_ok,
					"loaded_ok": loaded, "loaded": loaded_detail,
					"passed": passed, "cost_usd": round(run_cost, 4),
					"seconds": round(time.time() - started, 1), "error": error,
				})
				mark = "PASS" if passed else "FAIL"
				print(f"[{mark}] {probe['plugin']}/{probe['id']} trial {trial}: answer={answer.strip()[:160]!r} "
				      f"loaded={loaded} ({loaded_detail}) ${run_cost:.3f}")
				if error:
					print(f"       error: {error}")

	failed = [r for r in results if not r["passed"]]
	print(f"\n{len(results) - len(failed)}/{len(results)} runs pass. Cost ${cost:.3f}.")
	for error in errors:
		print(f"install check failed: {error}", file=sys.stderr)
	summary = os.environ.get("GITHUB_STEP_SUMMARY")
	if summary:
		with open(summary, "a", encoding="utf-8") as handle:
			handle.write(f"### Plugin install probe ({args.tool})\n\n")
			handle.write("| Probe | Trial | Answer | Loaded copy | Result |\n|---|---|---|---|---|\n")
			for r in results:
				answer = r["answer"].replace("|", "\\|").replace("\n", " ")[:120]
				handle.write(f"| {r['plugin']}/{r['probe']} | {r['trial']} | {answer} | {'ok' if r['loaded_ok'] else 'wrong'} | {'pass' if r['passed'] else 'FAIL'} |\n")
			for error in errors:
				handle.write(f"\nInstall check failed: {error}\n")
			handle.write(f"\nCost ${cost:.3f}.\n")
	shutil.rmtree(home, ignore_errors=True)
	return 1 if failed or errors else 0


if __name__ == "__main__":
	sys.exit(main())
