---
name: claude
description: "Starts Claude Code with model claude-opus-5-5 at high effort and standard speed, and runs it as a thin launcher: pass the task, wait in the foreground, resume the same session for fixes, and report. Use when the user says /claude or claude, or when a Project, cloud agent, or bot hands a coding task to Claude Code."
---

# Claude

Start Claude Code with model `claude-opus-5-5` and effort `high`. Do not use another model or another effort unless the user says so in this message.

Standard speed only, never fast mode: fast mode bills usage credits at API rates. Do not pass `fastMode` in `--settings` and do not run `/fast`.

Change the model or the effort by editing `claude-opus-5-5` and `high` in this file.

These rules apply to every caller: a Cursor Project coordinator, a Cursor cloud agent thread, Grok Bot, or any other harness. Claude does the reading, the coding, the self-review, and the whole git job: commit, push, and the pull request. The caller launches it, waits, checks the result, and reports.

## One task

```bash
claude -p --model claude-opus-5-5 --effort high --verbose --output-format stream-json --dangerously-skip-permissions "the task"
```

Read `session_id` from the stream. A follow-up:

```bash
claude -p --resume <session_id> --model claude-opus-5-5 --effort high --verbose --output-format stream-json --dangerously-skip-permissions "the message"
```

`stream-json` needs both `-p` and `--verbose`. Pass `--model` and `--effort` again on every resume, because the effort level does not carry over to a resumed session.

The `init` event in the stream shows `"model":"claude-opus-5-5"` and `"fast_mode_state":"off"`. If either differs, stop and report it. The `CLAUDE_CODE_EFFORT_LEVEL` environment variable overrides `--effort`, so leave it unset.

Auth is the environment secret `CLAUDE_CODE_OAUTH_TOKEN`. Never print it. If it is unset, stop.

On this project, a cloud agent runs that command in its own checkout. The parent does not write the code.

## Preflight

Before you start Claude, run these in its checkout:

```bash
gh auth status
git push --dry-run origin HEAD:refs/heads/<branch>
```

If either fails, stop and report the missing GitHub credential. Do not start Claude and push for it.

## Claude owns git

Claude commits, pushes the feature branch, and opens the PR into `main` with `gh pr create`. Fixes go to the same branch and PR. Do not tell Claude "no push" or "commit only". Do not push or open the PR on its behalf.

## Launch Claude without reading first

Do not read the spec or the code before you start Claude. Claude reads them itself. Pass Claude:

- the task,
- the spec link, such as the Notion URL,
- the branch and the PR target,
- the acceptance and verification requirements.

Then let Claude explore the repository.

## Prompt shape

Put these in the prompt:

1. The goal, in one or two sentences.
2. The spec link. Tell Claude to read it.
3. The branch to work on, and the PR target. The target is `main` unless the task says otherwise.
4. The constraints, such as no writes to production databases.
5. The definition of done, including the tests or checks that must pass.
6. The ending: commit, push the branch, open the PR into `main` with `gh pr create` or push to the existing PR, and report what changed, the PR link, and the `session_id`.

Example:

```text
Goal: <goal>.
Spec: <Notion URL>. Read it, including its Verification plan.
Branch: <branch>. Open the PR against main.
Constraints: <constraints>.
Done when: <tests and checks>.
When done, commit, push the branch, open the PR into main with gh pr create (or push to the existing PR), and reply with what you changed, the PR link, and your session_id.
```

## Run in the foreground

Run the command in the foreground and block until it exits. Use the longest timeout the harness allows. Do not start Claude in tmux or in the background and then poll it.

If the harness moves the command to the background at its timeout, wait on that process with the harness's wait tool. Do not use a `sleep` loop. Keep each wait short enough to notice a hang.

## Fix rounds and follow-ups

Resume the same session with `--resume <session_id>`. Do not start a new session for a fix.

Send a follow-up straight to the thread that holds the session. Do not route it back through a coordinator.

Keep the `session_id` where the next caller can find it, such as the PR body or the thread's report.

## After Claude finishes

The caller does only this:

1. Run the tests and CI checks the task requires.
2. Confirm the PR exists, targets `main`, and its head is Claude's last commit: `gh pr view <branch> --json baseRefName,headRefOid`. If not, resume Claude to fix it. Do not push or open the PR yourself.
3. Report.

Do not review Claude's diff line by line or redo its reasoning. If a test or check fails, resume the session with the failure output and wait again.

## Report

Keep the report short:

- what changed,
- the PR link,
- the test and CI status,
- the `session_id`.

## cursor-frontmatter.yml

```yaml
disable-model-invocation: true
```
