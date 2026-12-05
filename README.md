# skills

Khaled's skills for Claude, Cursor, and Codex. This repo is the only place they are written. To change a skill, follow the `edit-skills` skill in `personal-skills/skills/edit-skills/SKILL.md`.

## Layout

```
.claude-plugin/marketplace.json   marketplace that Claude reads
.cursor-plugin/marketplace.json   marketplace that Cursor reads
.agents/plugins/marketplace.json  marketplace that Codex reads
personal-skills/                  personal skills
factory/                          Factory: Spec, Build, Verify, and Ship
	evals/                        Factory's own checks and evals
scripts/
	check.py                      checks skills and plugin versions
	bump.py                       raises a plugin's version in all five places
	codex-cloud-setup.sh          installs the skills in a Codex cloud environment
```

Each plugin is a folder at the repo root with `plugin.json`, `.claude-plugin/plugin.json`, and `skills/<slug>/SKILL.md`. Factory doesn't depend on `personal-skills`, and `factory/evals/check_independence.py` keeps it that way. `factory/README.md` explains how to install Factory and how to move it to its own repo.

## Checks

The **Check skills** workflow runs on every pull request and every push to `main`. It fails when:

- a skill's `name` differs from its folder name or is not a lowercase slug.
- a description is missing or longer than 1024 characters.
- two skills share a name.
- a skill links to a relative file that does not exist.
- a file name uses `a__b` instead of a folder.
- a plugin's version differs between its five files.
- a pull request changes a plugin without raising its version.
- a Factory eval in `factory/evals` fails.

Run the same checks locally with `scripts/check.py --base origin/main`.

## How each tool gets updates

| Tool | Source | Update |
|---|---|---|
| Claude, local and cloud | The `skills` marketplace on claude.ai | Automatic when **Sync automatically** is on. Otherwise **Check for updates** on claude.ai. |
| Cursor, local and cloud | A Cursor team marketplace that tracks this repo | Automatic when **Auto Refresh** is on. Otherwise **Refresh** in the Cursor dashboard. |
| Codex on a Mac | `[marketplaces.skills]` in `~/.codex/config.toml` | `codex plugin marketplace upgrade`, then restart Codex. |
| Codex cloud | `scripts/codex-cloud-setup.sh` in the environment's setup script | Runs when Codex builds the environment. Needs the `SKILLS_GITHUB_TOKEN` secret. |

Claude updates from a merged pull request that raises the plugin version. A direct push to `main` may not start an update.
