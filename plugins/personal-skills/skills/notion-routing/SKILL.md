---
name: |-
  notion-routing
description: |-
  Pick the Notion tool by the workspace that owns the page: the Notion MCP for Khaled's Personal Workspace (Life OS, Skills, Factory skills) and Composio account Campaign17 for the startup workspace. Use before any Notion read or write, including every Factory phase, spec, and skill change.
notion_page_id: 42d89182-6e3e-8148-918c-f8b2fa8113c8
---

Pick the Notion route by the workspace that owns the page. Follow this before any Notion read or write.

## Personal Workspace

- This workspace holds Khaled's Life OS, the Skills database, the Factory skills, and personal specs.
- Use the Notion MCP server for this workspace. Its name depends on the host: the `Notion` connector in Claude, `Personal Workspace` in Cursor, and `personal-workspace` in Codex.
- If no Notion MCP server is available, use Composio with the account alias `Personal Workspace` (account `notion_ortiga-briggs`).

## Campaign17

- This is the startup workspace. Notion names it Academy17. It holds the startup's specs, docs, and product pages.
- Use Composio with the account alias `Campaign17` (account `notion_sice-antu`).
- The Notion MCP is not signed in to this workspace. Do not use it here.
- With the Composio CLI, pass `--account "Campaign17"`. With the Composio MCP tools, select the same account.

## When the owner is unclear

- Check the repo's `AGENTS.md` for the workspace that holds its specs.
- If it does not say, ask Khaled before you read or write.

## Never

- Never write to a workspace other than the one this skill picks.
- Never use another Composio Notion account. The others reach other workspaces or have expired.
