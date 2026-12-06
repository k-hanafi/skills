---
name: build-factory
description: "Implement an approved Factory spec or explicitly waived task on an isolated checkout and open one PR. Use for build-factory or the Build phase of Factory."
---
Implement the approved scope and leave one PR ready for Verify.

Read the spec from the Notion page that Spec returned. Use the Notion MCP.

1. Read the Notion spec and its approval, or the explicit waiver and agreed outcomes. Resolve missing approval before edits. Bring a material change in scope or behavior back to the user.
2. Confirm the repository, intended base, PR target, and assigned task branch. Reuse the task's existing worktree or dedicated cloud checkout. For independent local edits, use the harness's worktree support or a Git worktree when the harness can work in it. Verify the actual working directory and branch before editing. Preserve unfinished work. For an existing PR, continue from its latest task commit.
3. Implement the Git plan as reviewable commits in one PR. Reconcile any parallel changes on that branch before verification. Review the whole diff against the target. Apply [deslop](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/cursor-team-kit/skills/deslop/SKILL.md) to new code and [no-comments](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/no-comments/SKILL.md) to the diff. When a companion skill or its tools are unavailable, do the equivalent scoped review with the tools at hand. Rerun affected checks after cleanup.
4. Run [blast-radius](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/blast-radius/SKILL.md). Trace downstream behavior, identify the assumption the change depends on, and exercise it when possible. State any release risk that remains unproven.
5. Apply [technical-writing](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/technical-writing/SKILL.md). Push the branch and open the planned PR, or update the existing one. Use `type(scope): subject` for the title. Name a real symbol when it carries the change.

Write a one-minute PR briefing under 40 lines. Use these headings in order and drop empty ones.

- `## Why` gives the problem and links the spec or records the waiver.
- `## What changed` describes the behavior and the implementation decision that explains the diff.
- `## Scope` gives the reviewer the relevant boundaries.
- `## Tradeoffs` lists rejected choices only when a reviewer would reasonably ask about them.
- `## Blast Radius` summarizes what could break, the evidence about the safety assumption, and open risks.
- `## Verification` links evidence that exists. Verify adds or refreshes this section against the tested head.

Return the PR link, head commit, checks run, and anything Verify still needs to prove. Stop after Build when it was the requested phase.
