---
name: edit-skills
description: "Add, change, or remove one of Khaled's skills in the k-hanafi/skills repo and ship it to Claude, Cursor, and Codex through a pull request. Use whenever Khaled says add, create, update, change, edit, fix, improve, rename, or delete a skill, including a Factory skill."
---

The `k-hanafi/skills` repo is the only source of Khaled's skills. Every change goes through a pull request on that repo. Never edit an installed copy, such as `~/.claude/plugins`, `~/.cursor/plugins`, or `~/.codex/plugins`. The next update overwrites it.

## Where a skill goes

- Factory skills go in `factory/skills/<slug>/`. A skill is a Factory skill if it is part of Spec, Build, Verify, or Ship, or if it describes how Factory works. A Factory skill must not depend on a personal skill. `factory/evals/check_independence.py` fails if one does.
- Every other skill goes in `personal-skills/skills/<slug>/`.
- A skill is a folder with a `SKILL.md`. Extra files go in real subfolders, such as `references/` or `scripts/`. Link them from `SKILL.md` with paths relative to the skill folder.

## How to write a skill

`SKILL.md` starts with this frontmatter and nothing else in it:

```markdown
---
name: <slug>
description: "<what the skill does>. Use when <the words Khaled would say>."
---
```

- The slug is lowercase letters, digits, and single hyphens. It equals the folder name. It is also the command name.
- The description is one line of at most 1024 characters. Say what the skill does, then when to use it.
- Write the body in plain Markdown. Follow `technical-writing`.

## Steps

1. Get the repo. On Khaled's Mac it is at `~/repos/skills`. Run `git switch main && git pull` there. Anywhere else, run `gh repo clone k-hanafi/skills`.
2. Create a branch: `git switch -c skill/<slug>`.
3. Make the change. To rename a skill, rename its folder and its `name` together. To delete a skill, delete its folder.
4. Raise the version of each plugin you changed: `scripts/bump.py <plugin>`. Use `minor` as the second argument when you add, rename, or delete a skill.
5. Run `scripts/check.py --base origin/main`. If you changed Factory, also run each `factory/evals/check_*.py`. Fix every error and run them again.
6. Commit, push, and open a pull request with `gh pr create`. Follow `technical-writing` for the title and body.
7. Wait for the **Check skills** workflow to pass. If Khaled asked to review the change first, stop here and send him the pull request link.
8. Merge the pull request with `gh pr merge --squash --delete-branch`.

## How each tool gets the change

- Claude: the `skills` marketplace on claude.ai updates on its own when **Sync automatically** is on. If the skill is still missing, Khaled clicks **Check for updates** on that marketplace in claude.ai. Cloud sessions load the new version when they start.
- Cursor: the team marketplace updates on its own when **Auto Refresh** is on. Otherwise Khaled clicks **Refresh** on it in the Cursor dashboard. A running cloud agent keeps its old version. A new agent gets the update.
- Codex on Khaled's Mac: run `codex plugin marketplace upgrade`, then restart Codex.
- Codex cloud: the repo script `codex-cloud-setup.sh` copies the skills when Codex builds the environment. If a new task still has the old skill, reset the environment cache in the Codex environment settings.

## Report

Reply to Khaled with:

- What changed, in one line.
- The pull request link and its merge commit.
- The plugin and its new version.
- Which of the update steps above Khaled still needs to do.
