# Factory

Factory takes a change through four phases: Spec, Build, Verify, and Ship. Each phase is a skill you can run on its own, and `mode-factory` runs them in order.

| Skill | Phase |
|---|---|
| `mode-factory` | Turns on Factory mode. While it is on, it routes every request: answers it, builds a small change directly, or takes a larger change through the phases. |
| `spec-factory` | Walks the user through each design decision and the verification options, then writes the spec, with its Verification plan, for approval. |
| `build-factory` | Builds the approved spec on its own branch and opens one PR. |
| `verify-factory` | Proves the PR meets the approved Verification plan with real runs, and ties the evidence to the PR head. |
| `ship-factory` | Gets the PR to merge-ready, and merges and releases it only on the user's explicit go-ahead. |

## Factory stands alone

Factory doesn't depend on any skill outside this folder, so you can copy the folder into any repo or give it to someone else. `evals/check_independence.py` enforces that. A Factory skill may name only:

- another skill in `factory/skills`.
- an optional companion listed in `COMPANIONS` in that script. Each companion is public, and the step that names it works without it.

Every spec lives in a private Notion page that Spec creates through the Notion MCP. Your own skills can build on that. For example, a personal skill can say which Notion workspace holds your specs.

## Layout

```
factory/
	plugin.json                 plugin manifest for Cursor and Codex
	.claude-plugin/plugin.json  plugin manifest for Claude
	skills/<slug>/SKILL.md      one folder per skill
	docs/design.md              the design behind the skills, for people to read
	evals/                      checks and evals for the skills
```

To move Factory into its own repo with its history, run `git subtree split --prefix factory -b factory` in `k-hanafi/skills`. Then push the `factory` branch to the new repo.

## Install

Factory ships as the `factory` plugin in the `skills` marketplace, from the `k-hanafi/skills` repo. The repo is private, so each person needs read access to it.

**Claude:**

- In claude.ai, open the `skills` marketplace and install `factory`. Claude Code and cloud sessions then load it for your account.
- Or, in Claude Code only: run `/plugin marketplace add k-hanafi/skills`, then `/plugin install factory@skills`.

**Cursor:** open the `skills` marketplace in Cursor's plugin list and install `factory`. If the marketplace isn't there, a team admin imports `k-hanafi/skills` under **Dashboard → Plugins & MCPs → New marketplace → Import from a repository** and turns on **Enable Auto Refresh**.

**Codex:**

1. Add the marketplace and turn on the plugin in `~/.codex/config.toml`:

	```toml
	[marketplaces.skills]
	source_type = "git"
	source = "https://github.com/k-hanafi/skills.git"

	[plugins."factory@skills"]
	enabled = true
	```

2. Run `codex plugin marketplace upgrade`, then restart Codex.

**Codex cloud:** run `scripts/codex-cloud-setup.sh` from the environment's setup script. It installs every skill in the repo, Factory included.
