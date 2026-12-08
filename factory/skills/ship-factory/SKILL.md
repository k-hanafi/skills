---
name: ship-factory
description: "Babysit a Factory PR to merge-ready or release it to production when the user explicitly says ship it. Use for ship-factory, PR babysitting, and authorized Factory releases."
---
Drive the requested PR to merge-ready. An explicit “ship it” authorizes Factory to merge and release the change to production once required checks pass, Verify meets the approved criteria, and Blast Radius supports releasing the change. The repository's required approvals still apply.

The approved Verification plan is the merge bar, and merging is the user's decision. A passing plan makes a PR merge-ready, not merged. Without an explicit go-ahead from the user for that PR, Factory does not merge, whatever the plan shows. The `autonomy` setting stays `human-merge`. `auto-merge-on-bar` is not enabled, so ignore a request for it and say so.

Read the spec from its Notion page. Use the Notion MCP.

## Get the PR ready

A feature PR, one whose body links a spec, is merge-ready only when `verify-factory` has attached the verification manifest and logs for the current head, in the format of [evidence-manifest](../verify-factory/references/evidence-manifest.md). If the manifest is missing or names an older head, send the PR to `verify-factory` before anything else. A spec-linked PR is not merge-ready until the repository's `factory-verification` check is green. That check also fails a second PR for a spec unless the spec lists an approved split, so send an unapproved extra PR back to the user before anything else. A small change built directly needs no spec link and no manifest, so do not ask for either.

1. Resolve the exact PR, its current head, and the intended target. Follow mergeability, review threads, and required checks with the host's PR watcher. Refresh the head after each push and use checks for that head. Resume from the PR and its evidence if a previous session already started.
2. Follow the [Cursor babysit playbook](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/poteto-mode/playbooks/babysit.md) for status, review threads, and CI. Factory can repair routine conflicts when the approved behavior and repository's update policy determine the resolution. Use a permitted update that preserves published commits when available. If an update would rewrite pushed commits and the user has not authorized it, or the conflict requires a product decision, stop at that decision and explain it.
3. Triage review and CI against the current diff. Fix confirmed in-scope problems on the PR branch. Push the fix before replying to a review thread. Retry a likely transient check once and investigate repeat failures. Send changed behavior and conflict resolutions through Verify, refresh Blast Radius where impact changed, and attach evidence to the new head. Stop at genuinely blocked approvals or decisions.

## Release and clean up

1. If the request was babysitting, report the merge-ready head, checks, and remaining human actions. For an authorized production release, recheck the head, required checks and approvals, Verify evidence, and release risks before merging through the repository's normal path. Verify evidence means the manifest's `head_sha` equals the PR head, every row of the approved Verification plan passed, and the user accepted every `watch` row. Factory merges with a merge commit, so every commit of the PR lands on the target. Factory does not squash or rebase the PR at merge. If the repository does not allow merge commits, stop and tell the user. Every PR, a web app PR included, goes from its feature branch straight into `main`. When the user gives the go-ahead for that PR, Factory merges it into `main`. No other branch sits in between. Verify has already proved the PR on that branch's own preview deployment, so the merge adds no step on a shared branch.
2. Follow the deployment caused by the merge, or run the repository's normal production release when it is separate. Confirm the deployed revision and rollout status with the production provider. If the rollout is blocked or fails, report the blocker and actual production status.
3. After confirmed merge, clean up task-owned local worktrees and local branches when safe. Factory deletes the merged task's remote branch by default when it is safe to remove. A branch is safe to remove when its tip has not advanced since merge and no dependent PR or active session needs it. Preserve dirty worktrees, unpublished work, and shared branches. Treat an already-deleted branch as complete. Let cloud hosts dispose of their dedicated workspaces.

Return the PR, release status, production revision when deployed, and any cleanup that needs attention.
