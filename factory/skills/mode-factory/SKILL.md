---
name: mode-factory
description: "Turn on Factory mode. While it is on, route every request: answer it, build a small change directly, or take a larger change through Spec, Build, Verify, and Ship. Use when the user says mode-factory, Factory mode, or factory on, or asks to take a change through Factory."
---
Factory mode stays on for the rest of the session. Route every later request through this skill, even when the user does not mention Factory. Turn it off only when the user says so, such as "factory off". When it turns on, say so in one line.

## Route each request

Read the code the request touches before you decide. Base the route on the change, not on the wording of the request.

- **Answer.** The request is a question, an explanation, a review, or an investigation, and it changes no files. Answer it. Factory does nothing else.
- **Build directly.** The request changes files, and the request and the code make both the outcome and the approach clear. No product or architecture decision is open. Examples: a typo, a copy change, a dependency bump, a bug with an obvious cause and fix, or a rename inside one module. Load `build-factory`. A small change needs no spec link and no verification manifest, because verification costs time and money and is for real features. Do not link a Notion spec in the PR body, and do not run end-to-end `verify-factory` runs for it. State a one-line verification plan in the PR, such as "repo checks, auto", and run the repo's checks on the head. The builder checks its own small change in the same session. Stop at a verified PR, which here means the repo's checks pass on the head. Say in one line that you skip the spec and why. If a change turns out to need real verification, route it as a feature.
- **Spec first.** Load `spec-factory` when any of these is true:
	- The change adds a user-facing feature or workflow.
	- The user has to decide something: behavior, scope, a tradeoff, or a design choice.
	- The change crosses module or service boundaries, or it changes a data model, a schema, a migration, a public API, or a contract between components.
	- The change touches authentication, permissions, payments, data deletion, or production infrastructure.
	- The Git plan needs several commits that depend on each other.
	- You cannot say in one sentence how to check that the change works.
	- The user asks to see the options, to learn the tradeoffs, or to choose the design.
- **Resume.** The request continues earlier work. Start at the first phase that is not done. An approved spec starts at Build. A spec with no approved Verification plan is not approved, so it starts at Spec. A PR to verify starts at Verify. A PR to babysit, merge, or ship starts at Ship, or at Verify when a merge needs a verified head that is missing.

If the route is unclear, ask the user one question: spec it or build it directly. Give your recommendation and the reason. The user's words override your judgment in both directions. "Spec this" always gets a spec. "Skip the spec" is a waiver.

## Run the phases

| Phase | Skill | Starts when | Ends with |
|---|---|---|---|
| Spec | `spec-factory` | The route is Spec first. | A Notion page that the user approves, with its Decision log and Verification plan. |
| Build | `build-factory` | The spec is approved or waived, or the route is Build directly. | One PR and its head commit. |
| Verify | `verify-factory` | A PR head exists. | Passed, failed, or blocked for each Verification plan row, tied to that head. |
| Ship | `ship-factory` | The user asks to babysit, merge, or ship a PR. | Merge-ready, or released after "ship it". |

Only this skill moves work between phases. Each phase skill returns its result here.

1. **Spec gate.** Build starts only after the user approves the spec in chat or waives it. The approval covers the Decision log and the Verification plan. When the user says in chat that a spec is approved, that is the approval. Record it in the state block. Going back and forth on the spec page is part of Spec. If the approved outcome changes during Build or Verify, go back to Spec for a new approval.
2. **Verify failure.** Send a confirmed product failure back to Build for a fix commit on the same PR. Then verify the new head. Keep a missing environment or an unrelated failure open with its blocker.
3. **Ship gate.** The approved Verification plan is the merge bar. Merging is the user's decision. Ship starts only when the user asks to babysit, merge, or ship. Babysitting starts on any PR, verified or not, and it ends at merge-ready. An explicit instruction to ship, such as "ship it" or "ship PR 12", allows merge and release. "Get it ready" and "babysit" do not. Merge and release need a verified head, so run Verify first when the current head has no passing result.
4. **Stop point.** Stop where the request says. "Spec this" stops at approval. "Build it" stops at the open PR. "Verify this PR" stops at the result. "Get it merge-ready" stops at merge-ready. Without a named stop point, stop at a verified PR and report it.

## Keep the state on the PR

Keep this block at the end of the PR body. Update it at the end of every phase. A new session in any harness resumes from the block, without the original chat.

```
<!-- factory
spec: <Notion URL, "waived: <agreed outcome>", or "none: built directly">
approved: <date and spec version the user approved, or none>
plan: <approved Verification plan rows such as "V1-V5", or "direct: <one-line check>">
base: <branch>
branch: <branch>
phase: <spec | build | verify | ship>
status: <in progress | waiting on user | blocked | done>
verified-head: <commit SHA, or none>
evidence: <manifest comment URL, or none>
autonomy: human-merge
next: <next action or open decision>
factory: <plugin version, if the harness shows it>
-->
```

Before a PR exists, the Notion spec page is the record. To resume, read the block and continue at `phase`.

## Autonomy

The `autonomy` setting in the state block says who decides to merge. It has two values.

- `human-merge` is the default and the only active value. Factory takes a PR to merge-ready and merges only on the user's explicit go-ahead.
- `auto-merge-on-bar` is documented and off. It describes a future loop, in [autonomy](references/autonomy.md). Do not enable it. If a spec, a request, or a state block asks for it, treat it as `human-merge` and tell the user it is not enabled.

## Use the harness's workers

If the harness can start subagents or background workers, run a phase in one. Give it the state block and the spec link. Do not read the spec or the code for the worker first. It reads them itself. When the Build worker is Claude Code, follow build-factory's section for a Claude Code builder. Verify in a spec-first change runs in a separate worker with a fresh context by default. A small direct build may verify in the Build session. Otherwise, run the phase in this session.
