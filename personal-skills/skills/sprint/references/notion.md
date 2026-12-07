# The sprint page in Notion

This file describes the page that `scripts/create_sprint.py` creates. Khaled set this layout on 2026-12-05 and asked for the task ids on 2026-12-06. When you create or edit a sprint by hand, match it exactly.

## Sprint lists

A sprint is one row in the workspace's sprint list. The row's page holds the Tasks table.

| Workspace | Composio account | Sprint list | Data source id |
|---|---|---|---|
| Campaign17 | `Campaign17` | campaign17 Sprints | `8b7d5f42-d339-478e-bc53-172f43e8f868` |

No sprint list is on record for the Personal Workspace.

## Sprint row

| Field | Type | Value |
|---|---|---|
| Sprint | Title | The sprint title. |
| Prefix | Text | The prefix of the sprint's task ids, such as `MKT`. No two sprints share a prefix. |
| Northstar | Text | One or two sentences. |
| Deadline | Date | Empty when the sprint has no real deadline. |
| Status | Status | `Planned`, `Active`, or `Complete`. |

## Page body

The page body holds these blocks, in this order.

1. The Tasks table, as an inline database named `Tasks`. Its description is "One row is one outcome."
2. A second-level heading "Decisions", then one bullet per decision.
3. A second-level heading "Not yet specified", then one bullet per item.
4. A second-level heading "Out of scope", then one bullet per item.

A section with no items has no heading.

## Tasks table

| Field | Type | Value |
|---|---|---|
| ID | ID | The task id, such as `MKT-7`. The prefix is the sprint's prefix. Notion fills the number. |
| Task | Title | The task title. |
| Phase | Select | `Phase 1. Name`, `Phase 2. Name`, and so on. The colors, in phase order, are blue, yellow, purple, green, orange, pink, brown, and red. |
| Owner | Person | The person who owns the task. |
| Status | Status | `Waived` (red) and `To Do` (gray) in the group To-do. `In Progress` (blue) and `Waiting` (yellow) in the group In progress. `Done` (green) in the group Complete. |
| Priority | Select | `Low` (gray), `Medium` (yellow), or `High` (red). Empty unless Khaled sets a priority. |
| Due | Date | Empty unless Khaled sets a date. |
| Notes | Text | Empty unless a note is needed. |
| Links | Text | The link to the merged change, or to other work the task produced. |
| Blocked by | Relation to Tasks | The tasks that must end before this task starts. |
| Blocking | Relation to Tasks | The other side of Blocked by. Notion fills it. |
| Created | Created time | Notion fills it. The view sorts by this field. |

## View

The table has one view.

| Setting | Value |
|---|---|
| Name | By phase |
| Type | Table |
| Group | By Phase, in manual order, with empty groups shown |
| Sort | Created, oldest first |
| Wrap cells | On |
| Visible fields | ID, Task, Status, Blocked by, Links, Owner, in that order |
| Hidden fields | Phase, Priority, Due, Notes, Blocking, Created |

The first task of each phase is at the top of its group. The sort gives that order, so create the tasks in the order of the list. While the sort is on, Notion does not let a person drag rows.

## Task page

Each task's own page holds these blocks.

1. A second-level heading "Outcome", then one paragraph.
2. A second-level heading "Context", then one bullet per sentence. A task with no context has no Context heading.

## Find a task from its id

The id `MKT-7` has the prefix `MKT` and the number 7. A person can open the task at `https://www.notion.so/MKT-7`. The Notion search does not find a task by its id, so an agent makes these calls.

1. Find the sprint: `POST /v1/data_sources/{sprint list id}/query` with the filter `{"property": "Prefix", "rich_text": {"equals": "MKT"}}`.
2. Find the Tasks table: `GET /v1/blocks/{sprint page id}/children`, and take the block of type `child_database`.
3. Find the data source: `GET /v1/databases/{database id}`, and take the first item of `data_sources`.
4. Find the task: `POST /v1/data_sources/{id}/query` with the filter `{"property": "ID", "unique_id": {"equals": 7}}`.

## API calls

The script uses Notion API version `2025-09-03` through `composio proxy`.

| Step | Call |
|---|---|
| Check that the prefix is free | `POST /v1/data_sources/{sprint list id}/query` with a filter on Prefix |
| Create the sprint row | `POST /v1/pages` with the sprint list's data source as the parent |
| Create the Tasks table | `POST /v1/databases` with the sprint page as the parent, `is_inline` true, and the fields in `initial_data_source`. The ID field is `{"unique_id": {"prefix": "MKT"}}` |
| Add Blocked by and Blocking | `PATCH /v1/data_sources/{id}` with a `dual_property` relation that points at the same data source |
| Find the view | `GET /v1/views?database_id={id}` |
| Set the view | `PATCH /v1/views/{id}` with `name`, `sorts`, and `configuration` |
| Create a task | `POST /v1/pages` with the Tasks data source as the parent, the fields, and the page blocks in `children` |
| Write the sections | `PATCH /v1/blocks/{page id}/children` |
| Read the tasks in order | `POST /v1/data_sources/{id}/query` sorted by Created, oldest first |
| Find a person's user id | `GET /v1/users` |

## Limits

- Notion numbers the rows from 1 in the order they are created, and the count includes deleted rows. Create the ID field with the table. An ID field added to a table that once held 20 deleted rows starts at 21.
- Never delete the ID field. Notion keeps a deleted field under **Deleted properties**, and a table holds one ID field. The API cannot restore the deleted field, and the API cannot add a new one while the deleted field exists. A person restores the field in Notion: open the table's **Properties**, then **Deleted properties**, then **Restore**.
- A sprint list needs the Prefix field before the script runs. If the list has no Prefix field, add a Text field named `Prefix`.
- A view sort needs a field. A sort by the built-in created time fails, so the table has the Created field.
- A status option takes its group at creation, as `"group": "To-do"`, `"In progress"`, or `"Complete"`. An option with no group lands in To-do.
- A field id in a response is URL-encoded. Decode it before you send it in a view configuration.
- A relation can point only at a task that already exists. Create a blocker before the task that it blocks.
- `composio proxy` reads a body file only from the current folder.
- Tasks created in the same second can sort in either order. The script waits one second between tasks.
