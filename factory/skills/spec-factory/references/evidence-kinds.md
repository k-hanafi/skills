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
| Video | `yes` or `no`, with the reason, as [Video rows](#video-rows) says |
| Review | `auto`: assertions and the negative control decide. `watch`: the user opens the artifact and accepts it. |

## Kinds

- **API, MCP, or backend.** A script drives the real entry point against the local app and database. Evidence: a request and response transcript with secrets redacted, and the log of the repository's own tests. Add a video only when a real client makes the call and it writes records, as [Video rows](#video-rows) says. Assertions are exact outputs and status codes. The script fails on the base commit.
- **UI or design.** Baseline screenshots from the base commit, then after screenshots, with the same data and states, at fixed viewports: 390x844, 768x1024, and 1440x900. Add a pixel-diff image and one short video of the changed flow, as [Video rows](#video-rows) says. Use real clicks. Review: `watch`. A pixel-exact claim needs zero differing pixels against a frozen baseline.
- **Data or migration.** Apply the migration to a copy of the prior-schema database with representative rows. Evidence: the schema and row counts before and after, and the constraint checks. Re-run the migration to show it is safe to repeat. A production data change also needs a dry-run diff. Review: `watch`.
- **Agent or model behavior.** A committed eval set, usually 20 to 50 cases drawn from real failures, each with a reference solution. Graders check the final state, not the path. Run several trials. The plan gives the pass threshold and the allowed regression, such as pass@1 at least 90% and no lost case in the regression set. Compare with the score on the base commit. Save the transcripts.
- **Refactor.** Characterization tests, written first and green on the base commit. The same tests, unchanged, are green on the head. The diff touches no test files.
- **Bug.** The repro fails on the base commit and passes on the head.
- **Performance or hillclimb.** The agreed workload on the base commit and the head under comparable conditions, with the agreed threshold and protected cases.
- **Live environment.** One real check against the branch's own preview deployment or against production. Name the side effects and the cleanup. A preview may share the production database, so flag a write first. Review: `watch`.

## Video rows

A row gets a video only when it exercises a real user workflow end to end:

- **Real-client write.** A real client, such as an MCP client or the app's own frontend, makes an MCP or API call that writes records to the database. The video shows the call, the write, and the new records visible where a user would see them.
- **UI or design change.** The video shows the new component rendering and being used with real clicks.

No other row gets a video. Unit tests, migrations, refactors, bugs reproduced by a script, evals, and pure backend checks keep logs, transcripts, screenshots, and diffs.

- A video row defaults to review `watch`.
- The Cursor cloud agent verifier records the video with Cursor's native computer-use screen recording, against the PR branch's own preview deployment. Claude Code and other terminal harnesses do not record video, because they have no display.
- The first frame shows `git rev-parse HEAD` and the deployed revision of the preview.
- Link the video from the PR, as the evidence manifest in `verify-factory` says.

## Rules

- Every row names evidence that can fail.
- A run that cannot fail on the base commit proves nothing. Record the negative control result.
- A PR that changes tests to make a row pass fails that row.
- Use synthetic or redacted data for client workflows.
