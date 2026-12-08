# Evidence by change kind

The Verification plan has one row per claim. Each row has these fields.

| Field | Content |
|---|---|
| Row ID | V1, V2, and so on |
| Claim | One sentence the change must make true |
| Kind | One of the kinds below |
| Fixture | The exact starting state and data |
| Action | The exact command or flow |
| Assertions | Machine-checkable pass conditions with thresholds. The run exits non-zero on any miss. |
| Negative control | What the same run does on the base commit. For new behavior it must fail. For a refactor or a regression check it must pass on both. |
| Evidence | The artifacts the run returns |
| Review | `auto`: assertions and the negative control decide. `watch`: the user opens the artifact and accepts it. |

## Kinds

- **API, MCP, or backend.** A script drives the real entry point against the local app and database. Evidence: a terminal recording, a request and response transcript with secrets redacted, and the log of the repository's own tests. Assertions are exact outputs and status codes. The script fails on the base commit.
- **UI or design.** Baseline screenshots from the base commit, then after screenshots, with the same data and states, at fixed viewports: 390x844, 768x1024, and 1440x900. Add a pixel-diff image and one short screen recording of the changed flow. Use real clicks. Review: `watch`. A pixel-exact claim needs zero differing pixels against a frozen baseline.
- **Data or migration.** Apply the migration to a copy of the prior-schema database with representative rows. Evidence: the schema and row counts before and after, and the constraint checks. Re-run the migration to show it is safe to repeat. A production data change also needs a dry-run diff. Review: `watch`.
- **Agent or model behavior.** A committed eval set, usually 20 to 50 cases drawn from real failures, each with a reference solution. Graders check the final state, not the path. Run several trials. The plan gives the pass threshold and the allowed regression, such as pass@1 at least 90% and no lost case in the regression set. Compare with the score on the base commit. Save the transcripts.
- **Refactor.** Characterization tests, written first and green on the base commit. The same tests, unchanged, are green on the head. The diff touches no test files.
- **Bug.** The repro fails on the base commit and passes on the head.
- **Performance or hillclimb.** The agreed workload on the base commit and the head under comparable conditions, with the agreed threshold and protected cases.
- **Live environment.** One real check against the branch's own preview deployment or against production. Name the side effects and the cleanup. A preview may share the production database, so flag a write first. Review: `watch`.

## Rules

- Every row names evidence that can fail.
- A run that cannot fail on the base commit proves nothing. Record the negative control result.
- A PR that changes tests to make a row pass fails that row.
- Use synthetic or redacted data for client workflows.
