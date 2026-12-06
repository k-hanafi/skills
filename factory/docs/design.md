# Factory design

This is the design behind Factory's skills. It is a document for people, not a skill. Agents run the skills in `factory/skills/`. Where this page and a skill disagree, the skill is what runs.

**Design draft for the user's review.** Invoke `factory-mode` when a change deserves a deliberate spec and evidence that the result works. Spec, Build, Verify, and Ship also work on their own. Cursor Projects is the usual starting point. The same approved spec, branch, PR, and evidence can move between Cursor, Codex, and Claude Code.

## Factory mode

`factory-mode` reads the playbook, identifies what the request needs, and calls the appropriate skills. “Spec this migration” ends with a Notion link for review. “Verify this PR” starts from the PR and its acceptance criteria. “Take this through Factory” carries the work from the scope discussion through the agreed Ship boundary.

**Default route:** Spec → approval in chat → Build → Verify → Ship. A failed check sends work back to Build for a fix, then through Verify again. Reuse an approved spec or an existing PR when resuming. The user can explicitly waive a written spec in the prompt. A small diff, a confident worker, or an unattended run does not imply a waiver.

**Handoff between harnesses.** Pass the Notion spec link, approval or waiver, repository, base and working branch, PR and current commit when available, and the next outstanding check or decision. Keep the spec link on the PR so a new session can start there. Record approval against the reviewed spec revision or dated snapshot. A second harness should be able to answer “what did the user approve?” without the original chat.

**Who runs the work.** In a Cursor Project, the coordinator assigns jobs to cloud workers. Within another harness, use its available delegation tools or perform the phase in the current session. Crossing into another harness requires a launch tool or a human handoff. The skills carry the procedure in either case.

**Where the skills live.** The `k-hanafi/skills` repo is the authoring home. Factory is its own plugin in `plugins/factory`, and each harness installs it from that repo's marketplace. Each phase should be discoverable individually. Work specs are separate Notion documents that all participating sessions can read through MCP. This page describes the skills to build.

## Spec

**Result:** A Notion page the user can approve, with a picture of the design, an observable definition of done, and a Git plan for one PR. Use Spec for a feature, bug, refactor, performance problem, hillclimb, or agent loop.

**Start with the decision that shapes the rest.** Inspect the current behavior and relevant code. Bring the user a small round of questions that can be answered now. Offer a recommended answer and its tradeoff for each. After the answer, update the design and ask the next dependent question. Look up facts the repository can answer. Use the conversation for choices about behavior, scope, constraints, and cost. [Matt Pocock’s grilling skill](https://github.com/mattpocock/skills/blob/f72828b1963140a33111a18bb3c4c64ebac305bc/skills/productivity/grilling/SKILL.md)

**What goes on the spec page**

1. **Outcome and scope.** Who experiences the change? What happens today? Give a concrete example of the desired result. Identify the nearby work the user wants to leave out.
2. **Design and assumptions.** Draw the part of the system that changes. Label the entry point, owners, data that crosses each boundary, and relevant failure paths. A sequence diagram suits a request. A state diagram suits retries, cancellation, or an agent loop. Record the tradeoffs the user considered and which choice they made.
3. **Definition of done.** For each important claim, name the starting state, action, expected observation, pass condition, and artifact Verify will return. For a bug, specify how to reproduce it. For a refactor, name behavior that must survive. For a hillclimb, agree on an evaluation set, baseline, improvement target, and acceptable regressions. For an agent loop, include the stopping condition and a case that exercises it.
4. **Git implementation plan.** Name the repo, base branch or commit, working branch, and target PR branch. Break the work into reviewable commits in one PR. For each commit, state the change and how to check it. Identify dependencies so parallel workers start from the right code.
5. **Approval.** Return the Notion link in chat and invite edits. Build starts when the user approves in chat or has explicitly waived the written spec. On a waiver, carry their stated outcome and enough detail to verify it into the build handoff. If the desired behavior changes during implementation, bring the changed decision back to them.

**Example acceptance criterion.** For an Unscored filter, seed one company with a null score and another with a numeric zero. Select Unscored in the running app. Only the null-score company appears. Clear the filter and both reappear. The expected result tells Verify exactly what its recording must show.

## Build

**Result:** One PR on the planned branch, with a clean diff against the target branch and a link to the spec or explicit waiver.

Start from the intended base. A cloud worker uses its assigned isolated checkout. Independent local writers create or reuse task-owned worktrees. On resumption, preserve unfinished edits and continue from the latest task commit. Bring parallel changes together on the planned PR branch before final verification.

Implement the planned commits. Read the complete diff and remove incidental churn. Use `deslop` for new code that departs from the repository’s style. Use `no-comments` for the comment review. Run relevant checks after edits made during cleanup. Cursor publishes these as distinct procedures. [Cursor team kit deslop](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/cursor-team-kit/skills/deslop/SKILL.md) · [pstack no-comments](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/no-comments/SKILL.md)

**PR title:** `type(scope): subject`. Name a real symbol when it carries the change. For example, `fix(parser): preserve zero scores in parseScore` works when that function is the actual site of the fix.

**PR body:** Apply `technical-writing`. Keep the briefing under 40 lines and readable in one minute. Use these level-two headings in this order. Drop empty sections. Link longer evidence. [pstack technical-writing](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/technical-writing/SKILL.md)

- `## Why` — The problem, who hits it, and the spec link when available.
- `## What changed` — The behavior and the implementation choice that explains the diff.
- `## Scope` — The boundary a reviewer needs to know.
- `## Tradeoffs` — Only rejected alternatives a reviewer would reasonably ask about.
- `## Blast Radius` — Run `blast-radius`. Trace downstream callers and data, identify the assumption most likely to break, and exercise it when possible. Say what is still unproven. [pstack blast-radius](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/blast-radius/SKILL.md)
- `## Verification` — Verify fills this with observed results and artifact links. Build may open the PR before the evidence exists. Add this heading when there is a result to report.

## Verify

**Result:** Evidence on the PR showing whether the current change meets each acceptance criterion. The verifier judges the evidence against the bar agreed in Spec. If a check fails, the criterion stays open.

**Run the real path.** Find the repository’s existing verification skills and feature map first. Select the procedure that reaches the changed behavior through its normal entry point. Use the repository’s configured checks alongside that run. Where a repo lacks a reusable driver, exercise the real path directly and identify the gap. `create-verification-skill` creates repo-specific drivers. The repo’s maintenance cron runs `maintain-verification-skill` to keep them current. [Create](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/create-verification-skill/SKILL.md) · [Maintain](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/maintain-verification-skill/SKILL.md)

**Choose evidence that can disprove the claim**

- **CLI:** Run the actual command with a representative input. Capture the invocation, exit status, and relevant output.
- **UI:** Walk the changed flow in the running app. Capture the initial state, action, and visible result in a recording or screenshots. Cursor Cloud can record in its VM. In other cloud or local harnesses, check for browser or computer control and capture support. If the current host lacks them, hand the same commit and scenario to one that has them.
- **Pixel-exact UI:** Freeze the reference before changing the implementation. Fix viewport, state, fonts, and rendering conditions. Capture the candidate and diff both images. A pixel-exact claim needs zero differing pixels. Attach the baseline, candidate, and diff. If the reference itself needs to change, return that decision to the user. [pstack visual parity](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/poteto-mode/playbooks/visual-parity.md)
- **Parser or migration:** Replay a saved representative input against the changed code. For a migration, start from the prior schema and inspect the resulting rows and constraints. Link the fixture and relevant before-and-after output.
- **Performance or hillclimb:** Repeat the same workload under comparable conditions. Link both profiles or evaluation results, the measured change, and the agreed threshold. Show regressions on protected cases.
- **Storage:** Write through the real entry point and read the value back through the supported read path. Capture the input and observed value.
- **Agent loop:** Replay a representative task and a failure or stop case. Capture the relevant tool calls, final state, and agreed success or stop condition.

**Close the loop.** For each failed criterion, save the failing observation, diagnose the cause, add a fix commit, and rerun the scenario plus affected checks. Update the PR evidence against the new head. If a prerequisite is unavailable, identify the exact blocked check and the environment or decision needed. Keep that result open until observed. A change in the acceptance bar goes back to the user.

**PR evidence format:** One short line per claim: what ran, what happened, and a durable link to the artifact. Identify the tested commit once. Use a PR attachment or an artifact store the reviewer can access after VM teardown. Capture synthetic or redacted data for client workflows.

## Ship

**Ship authority.** “Babysit” takes the PR to merge-ready. An explicit “ship it” authorizes Factory to merge and release the change to production once required checks pass, Verify meets the approved criteria, and Blast Radius supports releasing the change.

Cursor’s babysit playbook has three modes: a single status check, review threads only, and driving a PR to merge-ready. It checks conflicts, review threads, then CI. It reports a conflict and stops before rebasing or force-pushing. It also separates babysitting from permission to merge. Factory would extend that behavior to repair routine conflicts. [Cursor babysit playbook](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/poteto-mode/playbooks/babysit.md)

1. **Watch the current head.** Follow the PR’s mergeability, unresolved review threads, and required checks using the host’s PR watcher. Refresh the head after every push so stale checks cannot clear the current change.
2. **Repair conflicts the spec resolves.** Suggested default: use the repo’s approved branch-update method. Regenerate a conflicted lockfile with the package manager when both dependency changes should survive. If both sides changed behavior and the approved spec cannot settle which to keep, bring the user the choice and its consequences. Preserve other contributors’ work.
3. **Resolve review and CI.** Check each finding against the diff. Fix a confirmed issue on the PR branch, push, then reply with the fix. Explain a dismissed finding with evidence. Retry a suspected transient check once, then investigate persistent failure. Send behavior-changing fixes and conflict resolutions back through Verify. Refresh the PR evidence.
4. **Release and confirm.** For “ship it,” check the latest PR head against all three release conditions and honor required repository approvals. If a condition is unmet, report what blocks release. Merge through the repository’s normal path. Use a merge commit, so every commit of the PR lands on the target. Do not squash or rebase the PR at merge. If the repository does not allow merge commits, stop and tell the user. If merging starts deployment, follow that rollout. Otherwise run the normal production release. Confirm which revision reached production and report the deployment result. If deployment fails, report the failed rollout and its status.
5. **Clean up after confirmed merge.** Confirm the host reports the PR merged into its intended target. Check branch ownership and tip, the worktree’s status, and whether another session or dependent PR uses it. Remove the task-owned local worktree and branch when safe. Factory deletes the merged task’s remote branch by default when it is safe to remove. If the host already removed it, cleanup is complete. Report any branch protection or dependency that prevents removal. Preserve dirty worktrees, post-merge commits, shared branches, and dependent branches. Report what remains and why. Cloud-hosted workspace disposal stays with the provider.

**Open decision for the user: updating a PR when the target branch changes**

Suppose someone merges a change into `main` while your PR is open. Factory can bring `main` into the PR branch with a merge commit, keeping the commits you already pushed. Another method, called rebase, replays the PR’s commits on the new `main`. That changes their IDs and usually requires replacing the branch history on the remote.

Suggested default for review: use the repository’s normal update method for routine conflicts. Ask the user before rewriting pushed history or choosing between two conflicting behaviors when the spec leaves the answer open.
