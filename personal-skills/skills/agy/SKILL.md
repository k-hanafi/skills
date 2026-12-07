---
name: agy
description: "Starts the Antigravity CLI with model neon. Use when the user says /agy or agy."
---

# Antigravity

Start the Antigravity CLI (`agy`) with model `neon`. Do not use another model unless the user says so in this message.

Change the model by editing `neon` in this file.

## One task

```bash
agy -p --model neon --output-format json --dangerously-skip-permissions "the task"
```

Read `conversation_id` from the JSON. A follow-up:

```bash
agy -p --conversation <conversation_id> --model neon --output-format json --dangerously-skip-permissions "the message"
```

Khaled uses the Google subscription. On a fresh VM, copy `/cursor/stores/self/internal/cli-auth/agy/` back into the agy credential cache before the command. Never print those files. If the login is missing, stop.

On this project, a cloud agent runs that command in its own checkout. The parent does not write the code.

## cursor-frontmatter.yml

```yaml
disable-model-invocation: true
```
