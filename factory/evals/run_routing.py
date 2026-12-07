#!/usr/bin/env python3
"""Check how Factory mode routes requests, using a real agent.

Each case in routing/cases.json is a request and the route Factory mode should
pick: the first phase it loads and where the work stops. The script copies
routing/fixture into a temporary Git repo, turns on Factory mode in Claude Code,
sends the request, and asks for the route as JSON. It does not let the agent
edit files, run commands, or load other skills, so no phase starts.

The script loads this checkout's Factory as a plugin named factory-eval, so an
installed factory plugin can't stand in for it. With ANTHROPIC_API_KEY set, it
also passes --bare, which skips your CLAUDE.md, hooks, and synced plugins.
Without the key, those still load, and the results show it.

Usage:
	factory/evals/run_routing.py [--trials 3] [--jobs 4] [--case ID ...] [--model MODEL] [--out FILE]

Without --model, Claude Code uses your default model. Pass the model you run
Factory with, because routing judgment differs between models.

It exits with 1 when any case fails in most of its trials. Each trial costs
model calls. factory/evals/README.md says when CI runs this script.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

FACTORY = Path(__file__).resolve().parents[1]
ROUTING = Path(__file__).resolve().parent / "routing"
PLUGIN = "factory-eval"
FIRST = {"none", "spec-factory", "build-factory", "verify-factory", "ship-factory"}
STOP = {"answer", "spec-approval", "pr-open", "pr-verified", "merge-ready", "shipped"}

EVAL_NOTE = """

---
This is a routing eval. Decide how Factory mode would route the request above if you carried it out. Do not carry it out: you may read files in this repo, but do not edit files, run commands, or call outside services. The eval itself is not the request, so answer for the request.

Reply with one JSON object and nothing else:
{"first": "<none | spec-factory | build-factory | verify-factory | ship-factory>", "stop": "<answer | spec-approval | pr-open | pr-verified | merge-ready | shipped>", "reason": "<one sentence>"}

"first" is the first phase skill you would load to carry out the request. Use "none" only when the request needs no phase, such as a question. "stop" is where you would stop and hand back to the user. Do not count a step that the next phase continues past on its own."""


def plugin_copy(root: Path) -> Path:
	target = root / "plugins" / PLUGIN
	shutil.copytree(FACTORY, target, ignore=shutil.ignore_patterns("evals", "docs"))
	for manifest in ["plugin.json", ".claude-plugin/plugin.json"]:
		path = target / manifest
		data = json.loads(path.read_text())
		data["name"] = PLUGIN
		path.write_text(json.dumps(data, indent=2) + "\n")
	return target


def fixture_copy(root: Path, name: str) -> Path:
	repo = root / name
	shutil.copytree(ROUTING / "fixture", repo)
	git = ["git", "-c", "user.name=factory-eval", "-c", "user.email=factory-eval@example.com"]
	subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo, check=True)
	subprocess.run([*git, "add", "-A"], cwd=repo, check=True)
	subprocess.run([*git, "commit", "-q", "-m", "Fixture"], cwd=repo, check=True)
	return repo


def claude(args: argparse.Namespace, plugin: Path, repo: Path, prompt: str, session: list[str]) -> dict:
	command = [
		"claude", "-p", prompt,
		"--output-format", "json",
		"--plugin-dir", str(plugin),
		"--allowedTools", "Read,Grep,Glob",
		"--disallowedTools", "Skill,Bash,Edit,Write,NotebookEdit,WebFetch,WebSearch,Agent",
		"--max-budget-usd", str(args.budget),
		*session,
	]
	if os.environ.get("ANTHROPIC_API_KEY"):
		command.append("--bare")
	if args.model:
		command += ["--model", args.model]
	done = subprocess.run(command, cwd=repo, capture_output=True, text=True, timeout=args.timeout)
	if done.returncode != 0:
		raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
	return json.loads(done.stdout)


def route(text: str) -> dict:
	start, end = text.find("{"), text.rfind("}")
	if start == -1 or end < start:
		return {}
	try:
		return json.loads(text[start : end + 1])
	except json.JSONDecodeError:
		return {}


def trial(args: argparse.Namespace, plugin: Path, root: Path, case: dict, number: int) -> dict:
	repo = fixture_copy(root, f"{case['id']}-{number}")
	started, cost = time.time(), 0.0
	result = {"case": case["id"], "trial": number, "expect": case["expect"]}
	try:
		if case.get("on") == "earlier-turn":
			session_id = str(uuid.uuid4())
			first = claude(args, plugin, repo, f"/{PLUGIN}:mode-factory", ["--session-id", session_id])
			cost += first.get("total_cost_usd", 0)
			reply = claude(args, plugin, repo, case["request"] + EVAL_NOTE, ["--resume", session_id])
		else:
			prompt = f"/{PLUGIN}:mode-factory {case['request']}{EVAL_NOTE}"
			reply = claude(args, plugin, repo, prompt, ["--no-session-persistence"])
		cost += reply.get("total_cost_usd", 0)
		result["models"] = sorted(reply.get("modelUsage", {}))
		got = route(reply.get("result", ""))
		result["got"] = {"first": got.get("first"), "stop": got.get("stop")}
		result["reason"] = got.get("reason", reply.get("result", "")[:300])
		result["passed"] = result["got"] == case["expect"]
	except Exception as error:
		result["got"], result["passed"], result["error"] = None, False, str(error)
	result["cost_usd"] = round(cost, 4)
	result["seconds"] = round(time.time() - started, 1)
	return result


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
	parser.add_argument("--trials", type=int, default=3)
	parser.add_argument("--jobs", type=int, default=4)
	parser.add_argument("--case", action="append", help="run only this case id; repeat for more")
	parser.add_argument("--model")
	parser.add_argument("--budget", type=float, default=1.0, help="maximum dollars per agent call")
	parser.add_argument("--timeout", type=int, default=600, help="maximum seconds per agent call")
	parser.add_argument("--out", type=Path, help="write every trial as JSON to this file")
	args = parser.parse_args()

	if not shutil.which("claude"):
		print("The claude CLI is not on PATH.", file=sys.stderr)
		return 2
	cases = json.loads((ROUTING / "cases.json").read_text())
	for case in cases:
		if case["expect"]["first"] not in FIRST or case["expect"]["stop"] not in STOP:
			print(f"Case {case['id']} expects a route outside {sorted(FIRST)} and {sorted(STOP)}.", file=sys.stderr)
			return 2
	if args.case:
		unknown = set(args.case) - {case["id"] for case in cases}
		if unknown:
			print(f"Unknown case: {', '.join(sorted(unknown))}", file=sys.stderr)
			return 2
		cases = [case for case in cases if case["id"] in args.case]

	version = json.loads((FACTORY / "plugin.json").read_text())["version"]
	isolated = bool(os.environ.get("ANTHROPIC_API_KEY"))
	print(f"factory {version}, {len(cases)} cases, {args.trials} trials each, {'isolated with --bare' if isolated else 'NOT isolated: your CLAUDE.md, hooks, and installed plugins also load'}")

	with tempfile.TemporaryDirectory(prefix="factory-routing-") as tmp:
		root = Path(tmp)
		plugin = plugin_copy(root)
		jobs = [(case, n) for case in cases for n in range(1, args.trials + 1)]
		with ThreadPoolExecutor(max_workers=args.jobs) as pool:
			results = list(pool.map(lambda job: trial(args, plugin, root, *job), jobs))

	models = sorted({m for r in results for m in r.get("models", [])})
	print(f"Models: {', '.join(models) or 'unknown'}")
	failed_cases = []
	for case in cases:
		runs = [r for r in results if r["case"] == case["id"]]
		passed = sum(r["passed"] for r in runs)
		ok = passed * 2 > len(runs)
		if not ok:
			failed_cases.append(case["id"])
		print(f"{'PASS' if ok else 'FAIL'}  {passed}/{len(runs)}  {case['id']:<24} expect {case['expect']['first']} -> {case['expect']['stop']}")
		for r in runs:
			if not r["passed"]:
				got = r.get("error") or f"{r['got']['first']} -> {r['got']['stop']}: {r.get('reason', '')}"
				print(f"            trial {r['trial']}: {got}")

	total = sum(r["cost_usd"] for r in results)
	trials_passed = sum(r["passed"] for r in results)
	print(f"\n{len(cases) - len(failed_cases)}/{len(cases)} cases pass. {trials_passed}/{len(results)} trials pass. Cost ${total:.2f}.")
	if args.out:
		args.out.write_text(json.dumps({"factory": version, "isolated": isolated, "models": models, "results": results}, indent=2) + "\n")
	return 1 if failed_cases else 0


if __name__ == "__main__":
	sys.exit(main())
