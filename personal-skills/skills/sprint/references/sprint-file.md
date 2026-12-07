# Sprint file

`scripts/create_sprint.py` reads one JSON file that holds the whole sprint. Write the file in a scratch folder, not in a repo. The script writes `SPRINT.state.json` next to the file.

## Fields

| Field | Required | Value |
|---|---|---|
| `workspace.composio_account` | Yes | The Composio account alias of the workspace. `notion-routing` names it. |
| `workspace.sprints_data_source_id` | Yes | The data source id of the workspace's sprint list. See `references/notion.md`. |
| `sprint` | Yes | The sprint title. |
| `northstar` | Yes | One or two sentences. |
| `prefix` | Yes | The prefix of the task ids: two to four capital letters, such as `MKT`. No other sprint in the list uses it. |
| `status` | No | `Planned`, `Active`, or `Complete`. The default is `Active`. |
| `deadline` | No | A date as `YYYY-MM-DD`. Leave the field out when the sprint has no real deadline. |
| `owner_id` | No | The Notion user id that owns every task. A task's own `owner_id` replaces this value. |
| `phases` | Yes | One to eight phase names, in order. The script writes each one as `Phase N. Name`. |
| `tasks` | Yes | The tasks, in the order they appear on the page. |
| `decisions` | No | A list of sentences for the Decisions section. |
| `not_yet_specified` | No | A list of sentences for the Not yet specified section. |
| `out_of_scope` | No | A list of sentences for the Out of scope section. |

## Task fields

| Field | Required | Value |
|---|---|---|
| `key` | Yes | The task id: the prefix, a hyphen, and the task's place in the list, such as `MKT-1` for the first task. `blocked_by` uses it. Notion shows the same id in the ID field. |
| `phase` | Yes | The number of the task's phase, starting at 1. |
| `task` | Yes | The title. At most ten words and 70 characters, with no period at the end. |
| `outcome` | Yes | One or two sentences that say what is true when the task is done. |
| `context` | No | One sentence or a list of sentences: the decisions that bind the task and what to read first. |
| `status` | No | `Waived`, `To Do`, `In Progress`, `Waiting`, or `Done`. The default is `To Do`. |
| `blocked_by` | No | A list of keys. Each key must belong to an earlier task. |
| `priority` | No | `Low`, `Medium`, or `High`. |
| `due` | No | A date as `YYYY-MM-DD`. |
| `links` | No | Text for the Links column, such as the URL of a merged change. |
| `notes` | No | Text for the Notes column. |
| `owner_id` | No | The Notion user id that owns this task. |

## Rules that the script checks

- Every required field has a value.
- The prefix is two to four capital letters, and no other sprint in the list uses it.
- Every key is the task id for its place in the list.
- After the run, every task in Notion has the id that the file gives it.
- The tasks of phase 1 come first, then the tasks of phase 2, and so on.
- Every `blocked_by` key names an earlier task.
- Every title fits the length limit and has no period at the end.

## Example

```json
{
	"workspace": {
		"composio_account": "Campaign17",
		"sprints_data_source_id": "8b7d5f42-d339-478e-bc53-172f43e8f868"
	},
	"sprint": "Marketplace MVP: data foundation for both sides",
	"northstar": "Nicola Wealth and the approved engineers each have a profile built from real sources. An agent drafts one PRD and one ranked list of engineers from those profiles.",
	"prefix": "MKT",
	"owner_id": "620a6fa9-27b5-476c-94ec-9c9c4e08a936",
	"phases": ["Data foundation", "Client side"],
	"tasks": [
		{
			"key": "MKT-1",
			"phase": 1,
			"task": "Create the marketplace database",
			"status": "Done",
			"outcome": "D1 database `marketplace` exists with the tables `entities`, `links`, `sources`, `source_entities`, and `profiles`.",
			"links": "apps/marketplace-web-app/migrations/0001_marketplace_foundation.sql"
		},
		{
			"key": "MKT-2",
			"phase": 1,
			"task": "Build the MCP server for the brain",
			"blocked_by": ["MKT-1"],
			"outcome": "An agent can find an entity, add a source, read a profile, and write a profile through one MCP server.",
			"context": [
				"Decision: every agent reads and writes the database through this server.",
				"Read `apps/marketplace-web-app/README.md` first."
			]
		},
		{
			"key": "MKT-3",
			"phase": 2,
			"task": "Add Nicola Wealth and its two representatives",
			"blocked_by": ["MKT-1"],
			"outcome": "One company entity and two representative entities exist, linked with `represents`."
		}
	],
	"decisions": [
		"Each entity has one free-form profile. An agent writes the profile from the entity's sources."
	],
	"not_yet_specified": [
		"The shape of the set questions. Khaled designs them after the first profiles exist."
	],
	"out_of_scope": [
		"A private flag on sources."
	]
}
```
