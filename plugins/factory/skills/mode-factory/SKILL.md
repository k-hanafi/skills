---
name: |-
  mode-factory
description: |-
  Run Khaled's Factory workflow across Spec, Build, Verify, and Ship. Use when he says mode-factory, Factory mode, or asks to take a change through Factory.
notion_page_id: 42a89182-6e3e-81ed-bd94-d58048031024
---

Route the task through the Factory phases that apply. Read the <mention url="https://app.notion.com/p/429891826e3e81a08fc3d745aa972e4e" /> for design context. Use the phase skills for execution.

## Choose the next phase

1. Identify the requested outcome and stopping point. For a new change, load `spec-factory`. For a handoff with an existing PR, recover the approved scope and continue at the first unfinished phase. Use the existing approved spec when resuming. Skip the written spec only when Khaled explicitly waives it. Carry the agreed behavior and verification criteria into Build on a waiver.
2. Wait for Khaled's chat approval of the specific spec revision before loading `build-factory`. A material change to the agreed outcome returns to Spec for approval.
3. Load `build-factory` to implement on the assigned branch and open or update one PR. Reuse the existing PR when resuming.
4. Load `verify-factory` for the current PR head. Send a confirmed product failure back to Build for a fix commit, then Verify again. A missing environment or unrelated failure stays open with its actual blocker. Continue while the evidence gives you an in-scope next step.
5. Load `ship-factory` when the current head is verified and the request calls for the full workflow, PR babysitting, or release. Babysitting ends at merge-ready. An explicit “ship it” authorizes the normal production release after checks, verification, blast radius, and repository approvals permit it.

A phase requested on its own ends at that phase's result. Respect a narrower stopping point such as “spec this,” “verify this head,” or “get it merge-ready.”

## Carry the work forward

When a Cursor Project coordinator can delegate, assign work with its native tools. In another harness, use its available tools or do the work in the current session. To continue elsewhere, pass the handoff below. Launch another harness only when an available tool can start that session and the request authorizes it.

Keep the Notion spec URL and approved revision or explicit waiver with the PR. Pass the repository, intended base, task branch, PR URL, current head, linked checks and artifacts, and the next open decision. Record the Factory skill revision or marketplace version when the harness exposes it. Use the task or PR as the shared record so a new session can resume without the original chat.
