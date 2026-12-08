# Autonomy

`autonomy` is a setting in the Factory state block. It says who decides to merge.

| Value | Status | Meaning |
|---|---|---|
| `human-merge` | Default, active | Factory takes a PR to merge-ready. It merges only when the user gives an explicit go-ahead for that PR. |
| `auto-merge-on-bar` | Documented, off | A future loop. The agent keeps building and verifying until the approved Verification plan passes, then merges itself. |

Factory does not enable `auto-merge-on-bar`. If a spec, a request, or a state block asks for it, treat the PR as `human-merge` and tell the user the setting is not enabled.

## Merge target

Every PR goes from its feature branch straight into `main`, for a web app too. The team is small, so there is no other branch in between. Each feature branch gets its own preview deployment, and Verify tests the PR there before the merge.

The user still decides each merge. `human-merge` is the only active setting, and it applies to every merge into `main`. Factory does not turn on `auto-merge-on-bar`.

## The future loop

When the user chooses to turn it on, the loop is this.

1. The Verification plan is approved with the spec. It is the bar.
2. Build makes the PR. Verify runs every row on the head in a separate agent and publishes the manifest.
3. If a row fails, Verify sends the finding to Build. Build adds a fix commit on the same PR. Verify reruns every row on the new head.
4. The loop repeats until every row passes on the current head and the negative controls fail on the base as expected.
5. Then the agent merges with a merge commit, through the repository's normal path, and follows the deploy.

## Guardrails to decide before turning it on

- A cap on iterations and cost. When the cap is reached, the loop stops and hands the PR to the user.
- No `watch` rows left unaccepted. A `watch` row still waits for the user unless the user changed it to `auto` in the plan.
- No merge for changes that touch authentication, permissions, payments, data deletion, or production infrastructure, whatever the plan shows.
- No change to the plan, the tests, or the fixtures inside the loop. A change to the bar goes back to the user.
- The user can set it for one task, one repository, or a kind of change, and can turn it off at any time.
- Required checks and the repository's required approvals still apply.

## Before the user trusts it

The user needs evidence that the bar catches broken changes. For example, a run of PRs where the plan failed a change that a person later found broken, and no PR that passed the plan was found broken. Review the plans and the evidence before widening the setting.
