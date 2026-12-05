---
name: ship-factory
description: "Babysit a Factory PR to merge-ready or release it to production when the user explicitly says ship it. Use for ship-factory, PR babysitting, and authorized Factory releases."
---
Drive the requested PR to merge-ready. An explicit “ship it” authorizes merging and releasing to production when required checks, Verify, and Blast Radius support release and the repo's approvals are satisfied.

Read and write specs where the repository's `AGENTS.md` says specs live. If it does not say, ask before you read or write one.

## Get the PR ready

1. Resolve the exact PR, its current head, and the intended target. Follow mergeability, review threads, and required checks with the host's PR watcher. Refresh the head after each push and use checks for that head. Resume from the PR and its evidence if a previous session already started.
2. Follow the [Cursor babysit playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/babysit.md) for status, review threads, and CI. Factory can repair routine conflicts when the approved behavior and repository's update policy determine the resolution. Use a permitted update that preserves published commits when available. If an update would rewrite pushed commits and the user has not authorized it, or the conflict requires a product decision, stop at that decision and explain it.
3. Triage review and CI against the current diff. Fix confirmed in-scope problems on the PR branch. Push the fix before replying to a review thread. Retry a likely transient check once and investigate repeat failures. Send changed behavior and conflict resolutions through Verify, refresh Blast Radius where impact changed, and attach evidence to the new head. Stop at genuinely blocked approvals or decisions.

## Release and clean up

1. If the request was babysitting, report the merge-ready head, checks, and remaining human actions. For an authorized production release, recheck the head, required checks and approvals, Verify evidence, and release risks before merging through the repository's normal path.
2. Follow the deployment caused by the merge, or run the repository's normal production release when it is separate. Confirm the deployed revision and rollout status with the production provider. If the rollout is blocked or fails, report the blocker and actual production status.
3. After confirmed merge, clean up task-owned local worktrees, local branches, and remote branches by default when safe. Check that the branch tip has not advanced since merge and that no dependent PR or active session needs it. Preserve dirty worktrees, unpublished work, and shared branches. Treat an already-deleted branch as complete. Let cloud hosts dispose of their dedicated workspaces.

Return the PR, release status, production revision when deployed, and any cleanup that needs attention.
