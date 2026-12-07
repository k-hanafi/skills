#!/usr/bin/env python3
"""Create a sprint page in Notion from a sprint file.

Usage:
	create_sprint.py SPRINT.json --check    check the file and print the task list
	create_sprint.py SPRINT.json            check the file, then create the sprint

The script calls the Notion API through `composio proxy`. It saves each
finished step in SPRINT.state.json next to the sprint file. If a run stops
early, run the same command again. The script skips the finished steps.

references/sprint-file.md describes the sprint file.
references/notion.md describes the page that this script creates.
"""

import json
import re
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

API = "https://api.notion.com/v1"
NOTION_VERSION = "2025-09-03"
STATUSES = ["Waived", "To Do", "In Progress", "Waiting", "Done"]
STATUS_COLORS = ["red", "gray", "blue", "yellow", "green"]
# Notion sorts each status into one of its three fixed groups.
STATUS_GROUPS = ["To-do", "To-do", "In progress", "In progress", "Complete"]
PRIORITIES = ["Low", "Medium", "High"]
PRIORITY_COLORS = ["gray", "yellow", "red"]
PHASE_COLORS = ["blue", "yellow", "purple", "green", "orange", "pink", "brown", "red"]
SHOWN = ["ID", "Task", "Status", "Blocked by", "Links", "Owner"]
MAX_WORDS = 10
MAX_CHARS = 70
SECTIONS = [("decisions", "Decisions"), ("not_yet_specified", "Not yet specified"), ("out_of_scope", "Out of scope")]


def check(spec: dict) -> list[str]:
	errors = []
	workspace = spec.get("workspace") or {}
	for field in ("composio_account", "sprints_data_source_id"):
		if not workspace.get(field):
			errors.append(f"workspace.{field} is missing")
	for field in ("sprint", "northstar"):
		if not str(spec.get(field) or "").strip():
			errors.append(f"{field} is missing")
	prefix = str(spec.get("prefix") or "")
	if not re.fullmatch(r"[A-Z]{2,4}", prefix):
		return errors + ["prefix must be two to four capital letters, such as MKT"]
	if spec.get("status", "Active") not in ("Planned", "Active", "Complete"):
		errors.append("status must be Planned, Active, or Complete")
	phases = spec.get("phases") or []
	if not 1 <= len(phases) <= len(PHASE_COLORS):
		errors.append(f"phases must hold 1 to {len(PHASE_COLORS)} names")
	tasks = spec.get("tasks") or []
	if not tasks:
		errors.append("tasks is empty")
	for name, _ in SECTIONS:
		if not isinstance(spec.get(name, []), list):
			errors.append(f"{name} must be a list of sentences")

	seen: list[str] = []
	last_phase = 0
	for index, task in enumerate(tasks, start=1):
		key = task.get("key")
		where = f"task {index} ({key})"
		title = str(task.get("task") or "").strip()
		if key != f"{prefix}-{index}":
			errors.append(f"task {index}: key must be {prefix}-{index}, the task id")
		if not title:
			errors.append(f"{where}: task is missing")
		if len(title.split()) > MAX_WORDS or len(title) > MAX_CHARS:
			errors.append(f"{where}: the title is longer than {MAX_WORDS} words or {MAX_CHARS} characters")
		if title.endswith("."):
			errors.append(f"{where}: the title must not end with a period")
		phase = task.get("phase")
		if not isinstance(phase, int) or not 1 <= phase <= len(phases):
			errors.append(f"{where}: phase must be a number from 1 to {len(phases)}")
		else:
			if phase < last_phase:
				errors.append(f"{where}: list the tasks of phase {phase} before the tasks of phase {last_phase}")
			last_phase = max(last_phase, phase)
		if task.get("status", "To Do") not in STATUSES:
			errors.append(f"{where}: status must be one of {', '.join(STATUSES)}")
		if task.get("priority") and task["priority"] not in PRIORITIES:
			errors.append(f"{where}: priority must be one of {', '.join(PRIORITIES)}")
		if not str(task.get("outcome") or "").strip():
			errors.append(f"{where}: outcome is missing")
		for blocker in task.get("blocked_by", []):
			if blocker not in seen:
				errors.append(f"{where}: blocked_by names {blocker}, which is not an earlier task")
		seen.append(f"{prefix}-{index}")
	return errors


def phase_name(spec: dict, number: int) -> str:
	return f"Phase {number}. {spec['phases'][number - 1]}"


def show(spec: dict) -> None:
	print(f"Sprint: {spec['sprint']}")
	print(f"Northstar: {spec['northstar']}")
	last = 0
	for task in spec["tasks"]:
		if task["phase"] != last:
			last = task["phase"]
			print(f"\n{phase_name(spec, last)}")
		blocked = f"  (blocked by {', '.join(task['blocked_by'])})" if task.get("blocked_by") else ""
		done = "  [Done]" if task.get("status") == "Done" else ""
		print(f"  {task['key']}  {task['task']}{done}{blocked}")
	for name, heading in SECTIONS:
		if spec.get(name):
			print(f"\n{heading}")
			for line in spec[name]:
				print(f"  - {line}")


class Notion:
	def __init__(self, account: str, folder: Path):
		self.account = account
		self.folder = folder

	def call(self, method: str, path: str, body: dict | None = None) -> dict:
		# composio reads a body file only from the current folder.
		args = [
			"composio", "proxy", f"{API}{path}", "--toolkit", "notion", "--account", self.account,
			"-X", method, "-H", f"Notion-Version: {NOTION_VERSION}", "-H", "content-type: application/json",
		]
		payload = self.folder / ".sprint-payload.json"
		if body is not None:
			payload.write_text(json.dumps(body))
			args += ["-d", f"@{payload.name}"]
		last = ""
		try:
			for attempt in range(4):
				out = subprocess.run(args, cwd=self.folder, capture_output=True, text=True)
				try:
					data = json.loads(out.stdout)
					data = data.get("data", data)
				except json.JSONDecodeError:
					data = None
					last = (out.stdout or out.stderr)[:500]
				if isinstance(data, dict) and data.get("object") != "error" and ("id" in data or "results" in data):
					return data
				if isinstance(data, dict):
					last = json.dumps(data)[:500]
					if data.get("code") not in ("rate_limited", "internal_server_error", "service_unavailable"):
						break
				time.sleep(2 * (attempt + 1))
		finally:
			payload.unlink(missing_ok=True)
		sys.exit(f"Notion call failed: {method} {path}\n{last}\nFix the cause, then run the same command again.")


def text(value: str) -> list[dict]:
	# Notion limits one text object to 2,000 characters.
	return [{"type": "text", "text": {"content": value[i : i + 2000]}} for i in range(0, len(value), 2000)]


def heading(value: str) -> dict:
	return {"object": "block", "type": "heading_2", "heading_2": {"rich_text": text(value)}}


def paragraph(value: str) -> dict:
	return {"object": "block", "type": "paragraph", "paragraph": {"rich_text": text(value)}}


def bullet(value: str) -> dict:
	return {"object": "block", "type": "bulleted_list_item", "bulleted_list_item": {"rich_text": text(value)}}


def task_body(task: dict) -> list[dict]:
	blocks = [heading("Outcome"), paragraph(task["outcome"])]
	context = task.get("context")
	if context:
		blocks.append(heading("Context"))
		lines = context if isinstance(context, list) else [context]
		blocks += [bullet(line) for line in lines]
	return blocks


def create(spec: dict, spec_path: Path) -> None:
	state_path = spec_path.with_suffix(".state.json")
	state = json.loads(state_path.read_text()) if state_path.exists() else {"tasks": {}}
	notion = Notion(spec["workspace"]["composio_account"], spec_path.parent)

	def save() -> None:
		state_path.write_text(json.dumps(state, indent=1))

	if "page_id" not in state:
		sprints = spec["workspace"]["sprints_data_source_id"]
		taken = notion.call("POST", f"/data_sources/{sprints}/query", {
			"filter": {"property": "Prefix", "rich_text": {"equals": spec["prefix"]}},
		})["results"]
		if taken:
			name = "".join(part["plain_text"] for part in taken[0]["properties"]["Sprint"]["title"])
			sys.exit(f"The sprint \"{name}\" already uses the prefix {spec['prefix']}. Pick another prefix.")
		properties = {
			"Sprint": {"title": text(spec["sprint"])},
			"Prefix": {"rich_text": text(spec["prefix"])},
			"Northstar": {"rich_text": text(spec["northstar"])},
			"Status": {"status": {"name": spec.get("status", "Active")}},
		}
		if spec.get("deadline"):
			properties["Deadline"] = {"date": {"start": spec["deadline"]}}
		page = notion.call("POST", "/pages", {
			"parent": {"type": "data_source_id", "data_source_id": sprints},
			"properties": properties,
		})
		state["page_id"], state["url"] = page["id"], page.get("url", "")
		save()
		print("Created the sprint page.")

	phases = [phase_name(spec, n) for n in range(1, len(spec["phases"]) + 1)]
	if "database_id" not in state:
		database = notion.call("POST", "/databases", {
			"parent": {"type": "page_id", "page_id": state["page_id"]},
			"title": text("Tasks"),
			"description": text("One row is one outcome."),
			"is_inline": True,
			"initial_data_source": {"properties": {
				"Task": {"title": {}},
				# Notion numbers the rows from 1 in the order the script creates them.
				"ID": {"unique_id": {"prefix": spec["prefix"]}},
				"Phase": {"select": {"options": [{"name": n, "color": c} for n, c in zip(phases, PHASE_COLORS)]}},
				"Owner": {"people": {}},
				"Status": {"status": {"options": [
					{"name": n, "color": c, "group": g} for n, c, g in zip(STATUSES, STATUS_COLORS, STATUS_GROUPS)
				]}},
				"Priority": {"select": {"options": [{"name": n, "color": c} for n, c in zip(PRIORITIES, PRIORITY_COLORS)]}},
				"Due": {"date": {}},
				"Notes": {"rich_text": {}},
				"Links": {"rich_text": {}},
				"Created": {"created_time": {}},
			}},
		})
		state["database_id"] = database["id"]
		state["data_source_id"] = database["data_sources"][0]["id"]
		save()
		print("Created the Tasks table.")

	source = state["data_source_id"]
	if "property_ids" not in state:
		updated = notion.call("PATCH", f"/data_sources/{source}", {"properties": {
			"Blocked by": {"relation": {"data_source_id": source, "dual_property": {"synced_property_name": "Blocking"}}},
		}})
		state["property_ids"] = {name: urllib.parse.unquote(p["id"]) for name, p in updated["properties"].items()}
		save()
		print("Added Blocked by and Blocking.")

	if not state.get("view_done"):
		ids = state["property_ids"]
		views = notion.call("GET", f"/views?database_id={state['database_id']}")["results"]
		columns = [{"property_id": ids[n], "visible": True} for n in SHOWN]
		columns += [{"property_id": ids[n], "visible": False} for n in ids if n not in SHOWN]
		notion.call("PATCH", f"/views/{views[0]['id']}", {
			"name": "By phase",
			"sorts": [{"property": "Created", "direction": "ascending"}],
			"configuration": {
				"type": "table",
				"properties": columns,
				"wrap_cells": True,
				"group_by": {
					"type": "select", "property_id": ids["Phase"],
					"sort": {"type": "manual"}, "hide_empty_groups": False,
				},
			},
		})
		state["view_done"] = True
		save()
		print("Set the By phase view.")

	for task in spec["tasks"]:
		if task["key"] in state["tasks"]:
			continue
		properties = {
			"Task": {"title": text(task["task"])},
			"Phase": {"select": {"name": phases[task["phase"] - 1]}},
			"Status": {"status": {"name": task.get("status", "To Do")}},
			"Blocked by": {"relation": [{"id": state["tasks"][b]} for b in task.get("blocked_by", [])]},
		}
		owner = task.get("owner_id") or spec.get("owner_id")
		if owner:
			properties["Owner"] = {"people": [{"id": owner}]}
		if task.get("priority"):
			properties["Priority"] = {"select": {"name": task["priority"]}}
		if task.get("due"):
			properties["Due"] = {"date": {"start": task["due"]}}
		for field, column in (("notes", "Notes"), ("links", "Links")):
			if task.get(field):
				properties[column] = {"rich_text": text(task[field])}
		row = notion.call("POST", "/pages", {
			"parent": {"type": "data_source_id", "data_source_id": source},
			"properties": properties,
			"children": task_body(task),
		})
		state["tasks"][task["key"]] = row["id"]
		save()
		print(f"Created {task['key']}  {task['task']}")
		# The view sorts by created time. A short wait keeps each task in its own second.
		time.sleep(1)

	if not state.get("body_done"):
		blocks = []
		for name, title in SECTIONS:
			if spec.get(name):
				blocks.append(heading(title))
				blocks += [bullet(line) for line in spec[name]]
		if blocks:
			notion.call("PATCH", f"/blocks/{state['page_id']}/children", {"children": blocks})
		state["body_done"] = True
		save()
		print("Wrote the sections below the table.")

	rows = notion.call("POST", f"/data_sources/{source}/query", {
		"page_size": 100, "sorts": [{"property": "Created", "direction": "ascending"}],
	})["results"]
	found = [
		(
			"{prefix}-{number}".format(**row["properties"]["ID"]["unique_id"]),
			"".join(part["plain_text"] for part in row["properties"]["Task"]["title"]),
		)
		for row in rows
	]
	wanted = [(task["key"], task["task"]) for task in spec["tasks"]]
	if len(wanted) <= 100 and found != wanted:
		sys.exit(f"The ids or the order in Notion differ from the sprint file.\nIn Notion: {found}\nIn the file: {wanted}")
	print(f"\nThe sprint has {len(wanted)} tasks with the ids and the order of the sprint file.\n{state['url']}")


def main() -> int:
	args = [a for a in sys.argv[1:] if a != "--check"]
	if len(args) != 1:
		print(__doc__.strip(), file=sys.stderr)
		return 2
	spec_path = Path(args[0]).resolve()
	spec = json.loads(spec_path.read_text())
	errors = check(spec)
	if errors:
		print("\n".join(errors), file=sys.stderr)
		return 1
	if "--check" in sys.argv[1:]:
		show(spec)
		return 0
	create(spec, spec_path)
	return 0


if __name__ == "__main__":
	sys.exit(main())
