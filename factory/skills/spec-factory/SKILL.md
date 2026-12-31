---
name: spec-factory
description: "Turn a feature, bug, refactor, performance change, hillclimb, or agent loop into a visual-first Notion spec for the user's approval. Draws the user workflows and scenarios as screens first. Then walks the user through each design decision as a decision card and through the verification options, so the user learns the choices and sets the bar the PR must meet. Use when the user says spec-factory or wants to define the work before building."
---
Produce a Notion spec that the user can review and a builder can execute. The spec does two jobs. It lets the user choose the design knowing the options. It fixes the bar the PR must meet to merge.

Every spec is visual first. The user sees the workflows and scenarios as screens before reading prose or answering a decision card.

Every spec lives in Notion. Use the Notion MCP and create a private page.

## Goal of the interview

The user wants to learn the decision space, not receive a finished design. For every real decision, explain how each option works, what it costs, and what it commits the user to. Do not pick a real decision for the user. A recommendation is advice with reasons. The user chooses, and may ask for more research first.

## Interview

1. Inspect the current behavior, relevant source, and repository rules. Resolve facts from the evidence before asking the user.
2. State the outcome and list the claims. A claim is one sentence the finished change must make true. Each claim becomes a row of the Verification plan. If you cannot say how to check a claim, it is not a claim yet.
3. Draw the first visual spec, as described in [visual-spec](references/visual-spec.md). Cover each user workflow and scenario the claims touch, and mark undecided parts as open. Send the user the link and ask what looks wrong before you present the first decision card.
4. List the design decisions in dependency order. A decision is real when more than one option is reasonable and the choice changes the architecture, the data model, a public contract, cost, security, how hard the choice is to undo, or how hard the change is to verify. Names, formatting, and anything the repository already dictates are trivia. Decide trivia yourself and list it on one "Defaults" line of the decision log.
5. Present each real decision as a decision card, as described in [decision-card](references/decision-card.md). Present one card at a time, or a small batch of up to three independent cards. Wait for the answers before asking a decision that depends on them. The user may choose an option, ask for a mix, ask a question, or ask you to research further. When asked to research, read the code, the docs, or run a small experiment, then present the card again with what you learned and your sources. Use the `grilling` skill if available to press on a weak answer. The card stays the format.
6. After each answer, record the decision in the Decision log, then update the design and every screen the answer touches.
7. When the design decisions are settled, present the verification options for each claim, as described in [verification-options](references/verification-options.md). The user picks an option for each claim, marks each row `auto` or `watch`, and approves which rows get a video and why. Write the Verification plan from those picks. Do not add evidence the user did not pick. Do not drop a claim without recording why.
8. Reuse the task's existing spec page. Otherwise create a private page. Give the participating harnesses its URL. If you cannot save the page, return the draft and name the Notion access blocker.

If the user tells you to decide for them, such as "use your recommendations", apply your recommendations and mark each log row "chosen by the agent on the user's instruction". Never infer that instruction from silence or from an unattended run. If you cannot reach the user, stop and return the cards.

## Write the spec

Use these sections in this order.

- **Visual spec.** Required in every spec. Link the canvas or page. Under it, list each workflow and scenario in order, with its image or text copy and the claim IDs it supports.
- **Outcome and scope.** Name who experiences the change, what happens today, what should happen, and the nearby work outside scope. List the claims.
- **Decision log.** One row per real decision: the question, the options considered, the option chosen, the reason, what it locks in, and who chose it with the date. Add the "Defaults" line for trivia. Keep a decision the user asked to revisit as a new row that supersedes the old one.
- **Design.** The visual spec shows what the user meets. This section shows what is behind it. Draw the relevant system. Label the entry point, component owners, data at each boundary, and important failure paths. Use a sequence, component, or state diagram as the design calls for. Embed a rendered diagram where supported or use a readable text diagram. Reference the decisions that drove it.
- **Verification plan.** Required in every spec. One row per claim, written from the user's picks. Choose the evidence from [evidence-kinds](references/evidence-kinds.md). Each row has a row ID, claim, kind, fixture, action, assertions, negative control, evidence, video mark with its reason, and review mode. A spec does not go to approval while a row lacks assertions, a negative control, or a review mode. For a bug, the repro is the fixture. For a refactor, name the behavior that must survive. For a performance or hillclimb task, give the workload, baseline, target, and any agreed limit on regressions. For an agent loop, give its stop condition and how to observe it. The approved plan is the merge bar: the PR is merge-ready only when every row passes at its head and the user has accepted every `watch` row.
- **Git plan.** Name the repository, base branch or pin, task branch, and PR target. The PR goes from the task branch straight into `main`, and the task branch gets its own preview deployment for Verify. One spec gets one PR, so break the work into reviewable commits in that PR. Plan more than one PR only when a deploy-order dependency forces it, such as a migration or queue that must be live in production before the code that uses it. Name that dependency in the spec and put the split on its own decision card. Without the user's approval on that card, the plan stays one PR. In an approved split, give each PR its own Verification plan rows. Give each commit a concrete change and check. Include the verification scripts and fixtures the plan names. Show dependencies between commits or parallel tasks.

## Approval

Return the Notion link and any open decision in chat. Stop at the approval point. Approval covers the Decision log and the Verification plan. The screens show what those two say, so a screen that contradicts them blocks approval. When the user approves, capture the approval against the reviewed revision or a dated snapshot, and record the version of the visual spec the user saw. After approval, a change to a decision, a plan row, or what a screen shows goes back to the user. If the user explicitly waives the written spec, pass the waiver, agreed scope, and verification criteria back to the caller.
