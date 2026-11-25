---
name: |-
  codex
description: |-
  Starts the Codex CLI with model astra at high reasoning effort. Use when the user says /codex, Codex, codex cli, astra, or asks to spin up Codex.
notion_page_id: 42389182-6e3e-81c5-bccb-f0c5e60afd35
---

Start Codex with model `astra` and reasoning effort `high`. Do not use another model or another effort unless the user says so in this message.

## Start

Interactive session, from the repo root:

```bash
codex -m astra -c model_reasoning_effort=high
```

One task, then exit. Pass the user's task as the quoted argument. Do not drop `-m astra` or `-c model_reasoning_effort=high`.

```bash
codex exec -m astra -c model_reasoning_effort=high "the task"
```

## If the command is missing

Say that `codex` is not on the PATH. Do not install it unless the user asks.

## Check

After it starts, the session model is `astra` and `model_reasoning_effort` is `high`. If Codex rejects the model or the effort, show that error and stop.

## cursor-frontmatter.yml

```yaml
disable-model-invocation: true
```
