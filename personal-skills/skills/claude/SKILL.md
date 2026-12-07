---
name: claude
description: "Starts Claude Code with model opus. Use when the user says /claude or claude."
---

# Claude

Start Claude Code with model `opus`. Do not use another model unless the user says so in this message.

Change the model by editing the `opus` value in this file.

## One task

```bash
claude -p --model opus --verbose --output-format stream-json --dangerously-skip-permissions "the task"
```

Read `session_id` from the stream. A follow-up:

```bash
claude -p --resume <session_id> --verbose --output-format stream-json --dangerously-skip-permissions "the message"
```

`stream-json` needs both `-p` and `--verbose`.

Auth is the environment secret `CLAUDE_CODE_OAUTH_TOKEN`. Never print it. If it is unset, stop.

On this project, a cloud agent runs that command in its own checkout. The parent does not write the code.

## cursor-frontmatter.yml

```yaml
disable-model-invocation: true
```
