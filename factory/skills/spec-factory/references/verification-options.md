# Verification options

Present these after the design decisions are settled. For each claim, show the options that apply, recommend one, and let the user choose. The user's picks become the Verification plan.

## Options

Order the options from simplest to most complex. Offer only the ones that apply to the claim.

| Option | What it is | Complexity | What it proves | What it does not prove | Fake-pass risk and defense |
|---|---|---|---|---|---|
| Existing checks only | The repository's own unit and integration tests, plus the new tests the change adds. | Low. Minutes to run. | Each function and rule behaves as the tests say. | That the real system works through its real entry point. | A test that cannot fail. Defense: the new tests fail on the base commit. |
| Scripted end-to-end run | A script drives the real entry point, such as an HTTP endpoint, a CLI, or an MCP tool, against a local app and database. It asserts exact outputs and records a request and response transcript. | Medium. A script and a fixture to maintain. | The whole path works, including wiring, auth, and storage. | How it looks and feels. Behavior in the live environment. | A script that asserts too little. Defense: list exact assertions in the plan, and run the script on the base commit, where it must fail. |
| Desktop run with screen recording | The Cursor cloud agent verifier clicks through the PR branch's preview deployment, takes before and after screenshots at fixed viewports, and records the flow with Cursor's native screen recording. Use it only for a video row: a real-client write or a UI change. | High. A browser, a fixture, and slow runs. | The user-visible flow works and looks as agreed. | Edge cases the flow does not touch. | A recording that skips the broken step, or JavaScript shortcuts instead of real clicks. Defense: before and after at the same data, real clicks only, assertions on visible text, and the user watches. |
| Live-environment check | A check against the branch's own preview deployment or against production, such as one real call, then cleanup. For a web app, this is a check against that branch's preview deployment at its live URL. | Medium. Needs credentials and a plan for side effects. | It works with real configuration and real data. | Behavior under cases it did not try. | A write that is not undone. Preview may share the production database, so a write on preview can change production data. Defense: flag every write, name the side effects, the cleanup, and who approves. Prove a migration on a seeded copy before it runs on preview. |
| Eval set | A set of cases with graders, several trials each, and a pass threshold, for agent or model behavior. | High. Cases, graders, and cost per run. | Quality across many inputs, and no loss on cases that passed before. | Inputs unlike the cases. | Cases that are too easy or graders that are too loose. Defense: build cases from real failures, give each a reference solution, grade outcomes, and compare with the base commit. |

Kind-specific options when the claim fits: a migration replay on a copy of the old database, characterization tests for a refactor, and a measured workload for performance.

For a web app, recommend the branch's preview URL when a live run can prove the claim. Local scripted runs stay the right option for unit-level claims and for claims proved on a seeded copy of the database.

## Card

```
Verification for claim <ID>: <the claim, in plain words>

Options, simplest first
A. <option>
   What it proves: ...
   What it does not prove: ...
   Complexity and cost: ...
   Fake-pass risk, and how the plan guards against it: ...
B. ...

Recommendation: <option>, because <reasoning>.
Video: yes or no, and why. Yes only for a real-client write or a UI or design change, as evidence-kinds says.
Review: auto or watch. Recommend watch for anything a person should see with their own eyes, such as a video row or a migration. A video row defaults to watch.

Your call: choose an option for this claim, or ask me to research.
```

## Rules

- Offer evidence that can fail. Every option names its fake-pass risk.
- Recommend the cheapest option that would catch a broken change, not the most impressive one.
- Say what the plan would not catch. The user decides whether that risk is acceptable.
- Ask for each claim, then confirm the whole plan once before writing it.
- Mark each row video yes or no with the reason, so the user approves the video scope with the plan. Do not add a video to a row that is not a real-client write or a UI or design change.
- Record the pick, the review mode, the video mark, and the reason in the plan.
