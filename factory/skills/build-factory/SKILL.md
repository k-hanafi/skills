---
name: build-factory
description: "Implement an approved Factory spec or explicitly waived task on an isolated checkout and open one PR. Use for build-factory or the Build phase of Factory."
---
Implement the approved scope and leave one PR ready for Verify.

Read the spec from the Notion page that Spec returned. Use the Notion MCP.

When Claude Code is the builder, the caller follows [When Claude Code is the builder](#when-claude-code-is-the-builder) instead of the steps below. Claude runs the steps itself.

1. Read the Notion spec, its visual spec, its Decision log, its Verification plan, and its approval, or the explicit waiver and agreed outcomes. Resolve missing approval before edits. A spec without an approved Verification plan is not approved, so return it to Spec. Build the workflows and the wording the screens show. Bring a material change in scope, behavior, a screen, or the plan back to the user. Do not weaken a test, an assertion, or a fixture to make a row pass.
2. Confirm the repository, intended base, PR target, and assigned task branch. Reuse the task's existing worktree or dedicated cloud checkout. For independent local edits, use the harness's worktree support or a Git worktree when the harness can work in it. Verify the actual working directory and branch before editing. Preserve unfinished work. For an existing PR, continue from its latest task commit. Work on a feature branch and open the PR from it straight into `main`, for a web app too. Push the branch so its own preview deployment builds. Verify tests that deployment, so Build does not merge to a shared branch to get one.
3. Implement the Git plan as reviewable commits in one PR. Add the verification scripts and fixtures the plan names in the same PR. Do not commit evidence artifacts, because Verify attaches them to the PR. Reconcile any parallel changes on that branch before verification. Review the whole diff against the target. Apply [deslop](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/cursor-team-kit/skills/deslop/SKILL.md) to new code and [no-comments](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/no-comments/SKILL.md) to the diff. When a companion skill or its tools are unavailable, do the equivalent scoped review with the tools at hand. Rerun affected checks after cleanup.
4. Run [blast-radius](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/blast-radius/SKILL.md). Trace downstream behavior, identify the assumption the change depends on, and exercise it when possible. State any release risk that remains unproven.
5. Apply [technical-writing](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/technical-writing/SKILL.md). Push the branch and open the planned PR, or update the existing one. Use `type(scope): subject` for the title. Name a real symbol when it carries the change.

A feature PR is one that carries a spec, so its body links the Notion spec. Open exactly one PR per spec. Open a second PR for the same spec only when the spec lists an approved split, and then put `split: approved - <dependency>` in the body of each PR. The repository's `factory-verification` check fails a second PR for a spec without that line. A feature PR is not done until `verify-factory` posts the manifest comment. Every feature PR must end with `verify-factory` attaching the verification manifest and logs to the PR, in the format [evidence-manifest](../verify-factory/references/evidence-manifest.md) gives. The repository's `factory-verification` check fails a PR that links a spec and has no manifest for its head. A small change that `mode-factory` builds directly needs no spec link and no manifest. Do not link a spec in its PR body, and do not run end-to-end verification for it.

Write a one-minute PR briefing under 40 lines. Use these headings in order and drop empty ones.

- `## Why` gives the problem and links the spec or records the waiver.
- `## What changed` describes the behavior and the implementation decision that explains the diff.
- `## Scope` gives the reviewer the relevant boundaries.
- `## Tradeoffs` lists rejected choices only when a reviewer would reasonably ask about them.
- `## Blast Radius` summarizes what could break, the evidence about the safety assumption, and open risks.
- `## Verification` links evidence that exists. Verify adds or refreshes this section against the tested head. Build may list the plan rows with status `not run`.

Return the PR link, head commit, checks run, and the plan rows Verify still needs to prove. Stop after Build when it was the requested phase.

## When Claude Code is the builder

A caller that hands Build to Claude Code, such as a Project coordinator, a cloud agent thread, or a bot, is a thin launcher. Claude reads the spec, writes the code, and reviews its own diff. The caller does not repeat that work. If a Claude Code launcher skill is installed, such as claude in Khaled's personal skills, follow it for the command and flags. These rules work without it.

1. Do not run step 1's spec read or step 3's whole-diff review in the caller. Do not read the spec or the code before you start Claude.
2. Preflight. In Claude's checkout, run `gh auth status` and `git push --dry-run origin HEAD:refs/heads/<branch>`. If either fails, stop and report the missing GitHub credential. Do not take over the push.
3. Pass Claude the spec link, the branch, the PR target `main`, the approved Verification plan rows as the acceptance requirements, and the constraints. Tell Claude to run steps 1 to 5 of this skill, commit, push the branch, open the one PR into `main` with `gh pr create` or push to the existing PR, and report what changed, the PR link, and its `session_id`. Claude does the whole git job. Do not tell it "no push" or "commit only", and do not push or open the PR on its behalf.
4. Run Claude in the foreground and block until it exits, with the longest timeout the harness allows. Do not start it in tmux or in the background and poll it. If the harness backgrounds the command, wait on the process with the harness's wait tool, not a `sleep` loop.
5. Send fix rounds and follow-ups to the same session with `claude -p --resume <session_id>`, passing the same `--model` and `--effort` flags as the first run. Claude pushes each fix to the same PR. Send them straight to the thread that holds the session, not back through a coordinator. Keep the `session_id` in the PR body or the report.
6. After Claude exits, run the tests and CI checks the task requires. Confirm the PR exists, targets `main`, and its head is Claude's last commit. If not, resume Claude to fix it. Do not review the diff line by line. If a check fails, resume the session with the failure output.
7. Return the PR link, head commit, test and CI status, the plan rows Verify still needs to prove, and the `session_id`.

Builders other than Claude Code follow steps 1 to 5 above unchanged.
