---
name: spec-factory
description: "Turn a feature, bug, refactor, performance change, hillclimb, or agent loop into a Notion spec for the user's approval. Use when the user says spec-factory or wants to define the work before building."
---
Produce a Notion spec that the user can review and a builder can execute.

By default, save the spec as a private page in the Notion workspace that the Notion MCP connects to. If the user names another place, use it. If the user has a Notion routing rule, such as a skill or an `AGENTS.md` line, follow it to pick the workspace and the tool.

## Interview

1. Inspect the current behavior, relevant source, and repository rules. Resolve facts from the evidence before asking the user.
2. Use the `grilling` skill if available. Otherwise ask a short round of decisions whose prerequisites are settled. Give a recommended answer and its tradeoff. Wait for the answers, update the design, then ask the next dependent questions. Resolve scope, assumptions, architecture, and meaningful alternatives with the user.
3. Reuse the task's existing Notion spec or create the page where the rule above puts it. Give the participating harnesses a stable URL they can read through Notion MCP. If you cannot save the page, return the draft and name the Notion access blocker.

## Write the spec

- **Outcome and scope.** Name who experiences the change, what happens today, what should happen, and the nearby work outside scope.
- **Design.** Draw the relevant system. Label the entry point, component owners, data at each boundary, and important failure paths. Use a sequence, component, or state diagram as the design calls for. Embed a rendered diagram where supported or use a readable text diagram. Record the assumptions and tradeoffs that drove the design.
- **Definition of done.** For each agreed outcome name the starting state, action, observed result, pass condition, and evidence to capture. For a bug include the repro. For a refactor include preserved behavior. For a performance or hillclimb task include workload, baseline, target, and any agreed limits on regressions. For an agent loop include its stop condition and how to observe it.
- **Git plan.** Name the repository, base branch or pin, task branch, and PR target. Break the work into reviewable commits in one PR. Give each commit a concrete change and check. Show dependencies between commits or parallel tasks.

Return the Notion link and any open decision in chat. Stop at the approval point. When the user approves, capture the approval against the reviewed revision or a dated snapshot. If the user explicitly waives the written spec, pass the waiver, agreed scope, and verification criteria back to the caller.
