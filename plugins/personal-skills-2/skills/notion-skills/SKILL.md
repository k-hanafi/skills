---
name: |-
  notion-skills
description: |-
  Use at the start of every session, and whenever someone creates, edits, or saves a skill. The Notion Skills database is the source of truth for Khaled's skills.
notion_page_id: 42189182-6e3e-813f-b1b4-c7a5e1ad678f
---

# Notion skills

The Skills database in Khaled Hanafi's Notion is the source of truth.

https://app.notion.com/p/50e24f9cf729420281e7c92f6dcc48e4

You MUST start every session by fetching the user's enabled skills in Notion via \\\`notion-get-enabled-skills\\\`.

## Start of a session

Call \\\`notion-get-enabled-skills\\\`. When a skill fits the task, call \\\`notion-download-skill\\\` with its page id and follow that copy. Strip the character U+2060 from the downloaded \\\`SKILL.md\\\` before you follow it. That character is only there so Notion keeps a list number that does not follow the previous number.

\\\`version\\\_id\\\` in the download is the content version. The same \\\`version\\\_id\\\` means the skill has not changed.

Notion page history is the version record. To read an older copy, use \\\`notion-view-version\\\`. To put a page back, use \\\`notion-restore-version\\\`.

## Create a skill

Create a page in that Skills database, then upload the skill directory with \\\`notion-upload-skill\\\`. Do not save the new skill only under \\\`.cursor/skills\\\`, \\\`\\\~/.cursor/skills\\\`, \\\`\\\~/.grok/skills\\\`, \\\`\\\~/.agents/skills\\\`, or a repo skill folder.

A skill directory needs \\\`SKILL.md\\\` with \\\`name\\\` and \\\`description\\\` in the frontmatter. The folder name matches \\\`name\\\`.

Before upload, walk each markdown file. If a line starts with a number, a period, and a space, and that number is not one greater than the previous numbered line in the same run, insert a blank line and put U+2060 between the number and the period. Leave fenced code alone. Put any frontmatter keys other than \\\`name\\\` and \\\`description\\\` in \\\`cursor-frontmatter.yml\\\` next to \\\`SKILL.md\\\`. Notion import keeps only \\\`name\\\` and \\\`description\\\`.

After the upload, turn the skill on with \\\`notion-update-skill-settings\\\`. Set \\\`enabled\\\` and \\\`use\\\_in\\\_connected\\\_agents\\\` to true. Set \\\`use\\\_automatically\\\` to false when the skill should run only when someone names it.

## Edit a skill

Edit the Notion page, or upload the changed directory to the existing page. A hand edit on the page is the new version. The next session reads it.

Cursor on this machine, Cursor cloud agents, and a Grok bot that uses Notion MCP all read the enabled skills from this database. Do not edit the copy under \\\`\\\~/.cursor/skills\\\` or \\\`/cursor/stores/user/skills\\\` and leave Notion unchanged. That copy is the mirror.

## Where a downloaded copy is installed

\\- Cursor local and Cursor cloud use the synced personal skills. Cloud agents read \\\`/cursor/stores/user/skills\\\`. Local Cursor reads that same set when Sync Skills for Cloud Agents is on (Settings, Agents, Context and Tools).\<br />- Grok reads \\\`\\\~/.grok/skills\\\` and \\\`\\\~/.agents/skills\\\` on the machine where Grok runs. A Grok bot whose Notion connection is this user reads the enabled skills through MCP.

\\\`scripts/sync\\\_notion\\\_skills.py\\\` copies changed skills from the Agent Skills API into those folders. It needs \\\`NOTION\\\_API\\\_KEY\\\` in the environment, a Notion connection with Read content, and the Skills database shared with that connection. It sends \\\`Notion-Version: 2026-03-11\\\`. It skips a plugin whose \\\`version\\\_id\\\` has not changed. It does not delete local copies if the plugin list fails partway through.
