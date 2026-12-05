---
name: |-
  spec-factory
description: |-
  Turn a feature, bug, refactor, performance change, hillclimb, or agent loop into a Notion spec for Khaled's approval. Use when he says spec-factory or wants to define the work before building.
notion_page_id: 42a89182-6e3e-8153-bcf4-e054b474b307
---

Produce a Notion spec that Khaled can review and a builder can execute.

Before any Notion read or write, follow `notion-routing`.

## Interview

1. Inspect the current behavior, relevant source, and repository rules. Resolve facts from the evidence before asking Khaled.
2. Use the `grilling` skill if available. Otherwise ask a short round of decisions whose prerequisites are settled. Give a recommended answer and its tradeoff. Wait for the answers, update the design, then ask the next dependent questions. Resolve scope, assumptions, architecture, and meaningful alternatives with Khaled.
3. Reuse the task's existing Notion spec or create a page in the requested Notion destination. Keep work specs outside the Skills database. Give the participating harnesses a stable URL they can read through Notion MCP. If you cannot save the page, return the draft and name the Notion access blocker.

## Write the spec

- **Outcome and scope.** Name who experiences the change, what happens today, what should happen, and the nearby work outside scope.
- **Design.** Draw the relevant system. Label the entry point, component owners, data at each boundary, and important failure paths. Use a sequence, component, or state diagram as the design calls for. Embed a rendered diagram where supported or use a readable text diagram. Record the assumptions and tradeoffs that drove the design.
- **Definition of done.** For each agreed outcome name the starting state, action, observed result, pass condition, and evidence to capture. For a bug include the repro. For a refactor include preserved behavior. For a performance or hillclimb task include workload, baseline, target, and any agreed limits on regressions. For an agent loop include its stop condition and how to observe it.
- **Git plan.** Name the repository, base branch or pin, task branch, and PR target. Break the work into reviewable commits in one PR. Give each commit a concrete change and check. Show dependencies between commits or parallel tasks.

Return the Notion link and any open decision in chat. Stop at the approval point. When Khaled approves, capture the approval against the reviewed revision or a dated snapshot. If Khaled explicitly waives the written spec, pass the waiver, agreed scope, and verification criteria back to the caller.
