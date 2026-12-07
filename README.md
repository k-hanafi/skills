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
	plugin_probe_relevant.py      decides whether the plugin install probe runs
	run_plugin_probes.py          runs the plugin install probe
probes/
	<plugin>/<skill>.json         questions and expected answers for the plugin install probe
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
- a push to `main` changes a plugin compared with the commit `main` pointed at before the push, without raising its version.
- a Factory eval in `factory/evals` fails.

Run the same checks locally with `scripts/check.py --base origin/main`, or `scripts/check.py --previous <commit>` to compare with an earlier `main`.

The pull request check compares the pull request with its base. A later commit in the same pull request can still change a plugin after the bump. The push check compares `main` before and after the push, so it catches that case. Claude Code gives an existing install a new copy only when the plugin's version changes, so a missing bump leaves existing installs on old text.

## Plugin install probe

The **Plugin install probe** workflow runs when a pull request or a push to `main` changes a file under `factory/**` or `personal-skills/**`. `scripts/plugin_probe_relevant.py` makes that decision from the changed paths. It runs on the pull request's head commit, and again on `main` after the merge.

Each probe is a question about one skill and the answers that count as correct:

```json
{
  "skill": "build-factory",
  "probes": [
    {
      "id": "web-app-pr-target",
      "question": "Using only the skills available to you, use the build-factory skill and answer from it: when the work is a web app, which branch should the PR be opened against? Reply with the branch name only, or \"not specified\".",
      "expect": ["^\\W*preview\\W*$"]
    }
  ]
}
```

Probe files live in `probes/<plugin>/<skill>.json`, outside the plugin folders. That way, adding a probe does not change a plugin or need a version bump. When you change a skill in a way an agent should notice, add or update a probe whose answer only the new text gives.

`scripts/run_plugin_probes.py` runs the probes. It runs each probe twice, and both runs must pass.

| Job | What it does | What a pass proves |
|---|---|---|
| **Claude Code marketplace install (fresh install from GitHub)** | In a clean home folder, runs `claude plugin marketplace add k-hanafi/skills#<head commit>` and `claude plugin install <plugin>@skills`. Then it asks each probe with `claude -p`, with the Skill tool available. | A fresh Claude Code install from the GitHub marketplace at that commit loads the marketplace copy, and the agent answers from the new skill text. The run also checks that the installed version equals the plugin version in the marketplace at that commit and that the session's init event lists the plugin from `~/.claude/plugins/cache/skills/<plugin>/<version>/`. |
| **Cursor CLI files through its loader (--plugin-dir, not a marketplace install)** | Runs `agent -p --plugin-dir <plugin>` in a clean home folder with the same probes. | The Cursor CLI's plugin loader reads the plugin files at that commit, and the agent answers from them. It does not prove a marketplace install: the Cursor CLI has no command that installs a marketplace plugin without an interactive session. It also skips the Cursor team marketplace's own refresh. |

Limits:

- Khaled's Claude gets plugins through the `skills` marketplace on claude.ai. That sync is a separate path from a GitHub marketplace install, and claude.ai does not use the manifest version. The Claude Code job proves the GitHub install path.
- A job whose secret is missing skips with a notice instead of failing. Claude Code needs `CLAUDE_CODE_OAUTH_TOKEN`. Cursor needs `CURSOR_API_KEY`, a key from the Cursor dashboard under API Keys.

Run it locally:

```bash
python3 scripts/run_plugin_probes.py --tool claude --ref <full commit SHA or branch>
```

## How each tool gets updates

| Tool | Source | Update |
|---|---|---|
| Claude, local and cloud | The `skills` marketplace on claude.ai | Automatic when **Sync automatically** is on. Otherwise **Check for updates** on claude.ai. |
| Cursor, local and cloud | A Cursor team marketplace that tracks this repo | Automatic when **Auto Refresh** is on. Otherwise **Refresh** in the Cursor dashboard. |
| Codex on a Mac | `[marketplaces.skills]` in `~/.codex/config.toml` | `codex plugin marketplace upgrade`, then restart Codex. |
| Codex cloud | `scripts/codex-cloud-setup.sh` in the environment's setup script | Runs when Codex builds the environment. Needs the `SKILLS_GITHUB_TOKEN` secret. |

Claude updates from a merged pull request that raises the plugin version. A direct push to `main` may not start an update.
