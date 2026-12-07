---
name: sprint
description: "Turn a large idea into a sprint: brainstorm with Khaled until he agrees on the scope, then create a Notion sprint page that lists high-level tasks by phase, each small enough for one build session. Use when Khaled says plan a sprint, make a sprint, create the sprint page, break this project into tasks or issues, or brings an idea too large for a few agent sessions. Also use to add tasks to a sprint, to update one, or to find a task from its id, such as MKT-7. Not for building a task, and not for a change that one session can finish."
---
# Sprint

A sprint is a project too large for a few agent sessions. This skill writes that project as a list of tasks, where each task fits one build session. The skill plans. It does not build.

Khaled builds each task later, in its own session, with whatever build workflow he picks. The sprint knows nothing about that workflow. So each task must make sense to an agent that never saw the brainstorm.

The work has three stages. Do them in order.

1. Brainstorm with Khaled until he agrees on the scope.
2. Draft the sprint in chat.
3. Create the sprint page.

After stage 3, keep the sprint current as tasks finish.

## Words

Use these words with these meanings, in chat and on the page.

- **Sprint:** one project and its list of tasks. One page in the tracker.
- **Northstar:** one or two sentences that say what Khaled can show when the sprint is done.
- **Phase:** a named group of tasks. Phases are numbered in the order the work happens.
- **Task:** one outcome that one build session can finish.
- **Task id:** the sprint's prefix, a hyphen, and the task's number, such as `MKT-7`. Khaled names a task to a coding agent by its id.
- **Decision:** something Khaled settled in the brainstorm that later work must follow.
- **Not yet specified:** work that is in scope but cannot be written as a task yet, because an open question comes first.
- **Out of scope:** work that Khaled ruled out of this sprint.

## Stage 1. Brainstorm

The brainstorm is long, and Khaled uses it to learn. Expect many turns before the scope is clear.

- Read every page and file he links before you answer. Quote his own words back when you ask about them.
- When a decision rests on a concept he has not used before, explain the concept and the trade-off first. Then give one recommendation and the reason. Do not hand him a list of options to weigh alone.
- Start from the smallest design that covers his cases. He changes direction often, and he rejects a design he cannot explain back. Add a part only when he names the case that needs it.
- Keep a running list of decisions in his words. When a new answer changes an earlier decision, say so and name both.
- Ask scope questions in numbered batches, grouped by topic. Put your default in brackets after each question. A question he skips keeps its default, and you tell him which defaults you took.
- When his answers change the picture, ask a second batch that builds on them. Do not carry on with defaults that his answers made stale.
- Do the work he asks for during the brainstorm, such as research or a scaffold. Record finished work so it enters the sprint as a done task.

Create no page, table, or task during this stage. An answer to one question is not approval of the scope, and your own offer to create the page does not count. Move to stage 3 only when he tells you to build the sprint.

Before you draft, you need an answer or a default for each of these.

- What the Northstar is.
- What the sprint covers, and whether it has a real deadline. A sprint can hold tasks that never get done.
- The phases and their order.
- The prefix for the task ids.
- Who owns the tasks.
- The first real subject, such as the first client, the first user, or the first dataset.
- What is out of scope.

## Stage 2. Draft the sprint in chat

Write the draft in chat. Khaled reads the task list as a plan he can hold in his head, so keep it high-level.

### Write each task

- One task is one outcome. A build session can take it from a spec to a merged change. If it needs two sessions, split it. If three tasks would land in one change, merge them.
- The title is a short command of at most ten words. Start with a verb and use real names. Write "Build the MCP server for the brain", not "Implement an MCP server on the Worker with four tools and sign-in".
- The title says what, never how. The build session decides how.
- A task can be a design or a decision, such as "Design the set questions for engineers".
- Give each task an outcome: one or two sentences that say what is true when the task is done.
- Give each task its context: the decisions that bind it, and the files or pages to read first. The outcome and the context go on the task's own page, not in the table. They let a new session start the task without the brainstorm.
- Mark a task blocked by another task only when it cannot start before that task ends. A blocker must come earlier in the list.

### Give each task an id

Khaled tells a coding agent which task to build by its id, such as "build MKT-7". An id must be short enough to say aloud and to type from memory.

- Pick one prefix for the sprint: two to four capital letters from the sprint's name, such as `MKT` for a marketplace sprint. Each sprint in the workspace has its own prefix.
- Number the tasks from 1 in the order of the list. The id is the prefix, a hyphen, and the number.
- An id never changes. A task keeps its id when its title, its phase, or its status changes.
- A number is never used twice. A task added later takes the next free number, whichever phase the task is in.
- Name a task by its id and its title wherever you write about it: in the draft, in a blocker, and in chat.

### Order the list

- Use three to five phases. Name each one for its part of the project, such as "Data foundation" or "Client side".
- List the phases in the order the work happens. Inside a phase, list the first task first.
- Include work that the brainstorm already finished, marked Done.
- Include tasks that may never get done. The sprint is the full list, not a promise.
- If the list passes about 30 tasks, tell Khaled that it reads as two sprints.

### Show the draft

Show these parts, in this order.

1. The Northstar.
2. The tasks, grouped by phase. Each line starts with the task id.
3. Not yet specified.
4. Out of scope.
5. The defaults you took.

Then wait for his go-ahead.

## Stage 3. Create the sprint page

The tracker is Notion. [references/notion.md](references/notion.md) describes the exact page: the fields, the view, and the sections. Khaled set that layout, so match it exactly.

1. Pick the workspace with `notion-routing`. Look up its sprint list in [references/notion.md](references/notion.md). If the workspace has no sprint list on record, ask Khaled where sprints live. Do not create one.
2. Write the sprint file. [references/sprint-file.md](references/sprint-file.md) gives the format.
3. Run `scripts/create_sprint.py SPRINT.json --check`. Fix every error it prints.
4. Run `scripts/create_sprint.py SPRINT.json`. The script creates the page, the Tasks table, the view, the tasks, and the sections. Then it compares the order of the tasks in Notion with the sprint file.
5. If the run stops early, run the same command again. The script skips the steps that finished.

If the `composio` command is missing, or the workspace is reached another way, create the page by hand from [references/notion.md](references/notion.md).

Reply with the link to the sprint, the task list with the ids, and each choice you made for him.

## Keep the sprint current

- **Add a task:** create it after the other tasks of its phase, with its outcome, its context, and its blockers. The tracker gives the task the next free number. Tell Khaled the new id.
- **Finish a task:** set Status to Done and put the link to the change in Links. Add each decision that the work settled to Decisions.
- **Clear up an open question:** when a finished task makes a "Not yet specified" item clear, write the item as tasks and remove it from that section.
- **Drop a task:** set Status to Waived and add one line to Out of scope. Do not delete a task unless Khaled asks.
- **Change the scope:** update the Northstar, then tell Khaled which tasks no longer serve it.

## What a build session reads

A session that builds one task needs only the sprint page and the task page. Khaled names the task by its id.

1. Find the task from its id. [references/notion.md](references/notion.md) gives the calls.
2. Read the Northstar and Decisions on the sprint page.
3. Read Outcome and Context on the task page.
4. Set Status to In Progress.
5. When the change merges, set Status to Done and put its link in Links.

## Move to another tracker

Everything that is specific to Notion lives in `references/notion.md` and `scripts/create_sprint.py`. To use another tracker, such as Linear, replace those two files. The stages, the words, and the task rules stay the same. Keep the task ids. If the tracker has ids of its own, such as Linear, use them.

## Credit

The idea of a shared list of small tickets for work too large for one session comes from Matt Pocock's `wayfinder` skill. That skill plans the decisions to make. This skill plans the work to build.
