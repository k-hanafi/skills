---
name: codex
description: "Starts the Codex CLI with model gpt-6.2-sol at high reasoning effort. Use when the user says /codex, Codex, codex cli, gpt-6.2-sol, or asks to spin up Codex."
---

# Codex

Start Codex with model `gpt-6.2-sol` and reasoning effort `high`. Do not use another model or another effort unless the user says so in this message.

## Start

Interactive session, from the repo root:

```bash
codex -m gpt-6.2-sol -c model_reasoning_effort=high
```

One task, then exit:

```bash
codex exec -m gpt-6.2-sol -c model_reasoning_effort=high "the task"
```

Pass the user's task as the quoted argument. Do not drop `-m gpt-6.2-sol` or `-c model_reasoning_effort=high`.

Change the model or the effort by editing `gpt-6.2-sol` and `high` in this file.

Cloud wrapper, one task:

```bash
codex exec --json -m gpt-6.2-sol -c model_reasoning_effort=high --dangerously-bypass-approvals-and-sandbox "the task"
```

A follow-up is `codex exec resume <session_id> "the message"`. On a fresh VM, copy `/cursor/stores/self/internal/cli-auth/codex-auth.json` to `~/.codex/auth.json` first. Never print that file. On this project, a cloud agent runs the command in its own checkout.

## If the command is missing

Say that `codex` is not on the PATH. Do not install it unless the user asks.

## Check

After it starts, the session model is `gpt-6.2-sol` and `model_reasoning_effort` is `high`. If Codex rejects the model or the effort, show that error and stop.

## cursor-frontmatter.yml

```yaml
disable-model-invocation: true
```
