# Factory evals

Each `check_*.py` script here checks the Factory skills and exits with a non-zero code when it fails. CI runs every one of them on each pull request. Run one locally with `python3 factory/evals/<script>`.

| Script | Fails when |
|---|---|
| `check_independence.py` | a Factory skill names a skill outside `factory/skills` that isn't an optional companion, or links to a companion without pinning it to a commit. It still works after Factory moves to its own repo. |
| `check_ship_rules.py` | `ship-factory` drops the "ship it" release rule, the human-merge rule, the autonomy-off rule, the remote-branch cleanup rule, or the merge-commit rule. |
| `check_merge_target.py` | a skill drops the rule that every PR, a web app PR included, goes from its feature branch straight into `main`, or the rule that Verify tests the branch's own preview deployment and stops when there is none. It also fails when any Factory text or probe tells an agent to target or merge into a `preview` branch. |
| `check_verification_plan.py` | a skill drops a rule of the interactive spec stage (the visual spec, decision cards, the decision log, interactive verification options), the required Verification plan, the evidence-to-head binding, the separate-verifier tiering, or the human-merge bar and the off-by-default autonomy setting. It also fails when a reference file is missing or the two `evidence-kinds.md` copies differ. |
| `check_one_pr.py` | a skill drops the one-PR-per-spec rule, the approved-split exception with its named dependency and decision card, or the manifest format that the repository's `factory-verification` check reads (marker, json block, pending with a reason, head SHA pin). It also fails when a small change loses its exemption from the spec link and the manifest. |

To add an eval, add a `check_<what>.py` script here that uses only the Python standard library and reads paths relative to `factory/`. Then add a row to this table.

## Routing eval

`run_routing.py` checks how `mode-factory` routes requests, with a real agent. Each case in `routing/cases.json` is a request, the first phase skill Factory mode should load, and where the work should stop. The script runs each case in a copy of `routing/fixture`, a small Python app, and asks Claude Code for the route as JSON. The agent can read files but cannot edit them, run commands, or start a phase.

```
factory/evals/run_routing.py --model opus --trials 3 --out results.json
```

- Pass the model you run Factory with. On factory 1.2.1, Opus routed 60 of 60 trials correctly and Haiku routed 53 of 60.
- A case passes when most of its trials pass. The script exits with 1 when a case fails.
- Each trial makes one or two model calls.

`.github/workflows/routing-eval.yml` runs `python3 factory/evals/run_routing.py --model opus` when any of these is true:

- A pull request is opened, reopened, or updated, and the diff changes a file under `factory/skills/mode-factory/`.
- That pull request changes `factory/skills/*/SKILL.md`, and the `description` in that file's frontmatter differs from the base commit. The workflow matches those paths, then diffs each description against the base and skips the eval when no description changed.
- Someone adds the label `run-routing-eval` to the pull request.
- Someone starts the workflow from the Actions tab.

The workflow installs the Claude Code CLI and authenticates with the repository secret `CLAUDE_CODE_OAUTH_TOKEN`. It does not set `ANTHROPIC_API_KEY`. When that secret is missing, the job prints a notice and skips the eval. The job does not fail.

With `ANTHROPIC_API_KEY` set, the script passes `--bare`, so your CLAUDE.md, hooks, and installed plugins don't load. Without the key, they load next to this checkout's Factory, which the script names `factory-eval`. The workflow leaves the key unset. A GitHub-hosted runner has none of those files, and the run uses this checkout's Factory.

To add a case, add an object to `routing/cases.json` with an `id`, a `request`, an `expect` route, and a `why`. Set `"on": "earlier-turn"` to turn on Factory mode in an earlier turn than the request.
