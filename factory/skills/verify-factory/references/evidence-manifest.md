# Evidence manifest

Verify publishes one manifest for each tested head. The manifest is what binds the evidence to a commit.

## Where evidence lives

In v1, evidence is PR artifacts plus one manifest comment on the PR.

- Post screenshots, recordings, and logs as artifacts on the PR. In Cursor, that is the cloud agent's artifacts with "Allow posting artifacts to GitHub" turned on. In another harness, attach files to the PR in the way the host supports.
- Keep one comment on the PR with the manifest and the links. Edit it in place after each run.
- Do not commit evidence to the PR branch. A new commit would change the head the evidence is meant to prove.

Future option, not part of v1: a `factory-evidence` branch in the repository, with files at `<pr>/<sha7>/`, for retention that outlives the host. Add it only when the user decides to.

## Fields of `evidence.json`

```
{
	"head_sha": "<full SHA of the tested PR head>",
	"base_sha": "<full SHA of the base used for negative controls>",
	"spec": "<Notion URL>",
	"preview_url": "<URL of the PR branch's preview deployment, or null when no row used one>",
	"preview_commit": "<full SHA that the preview deployment was built from>",
	"spec_revision": "<revision or date the user approved>",
	"runner": "<agent id or session>, separate | same-session",
	"started_at": "<time with its zone>",
	"rows": [
		{
			"id": "V1",
			"status": "passed | failed | blocked | untested",
			"review": "auto | watch",
			"accepted_by": "<user, or null>",
			"accepted_at": "<time, or null>",
			"command": "<exact command or flow>",
			"exit_code": 0,
			"assertions": [{"text": "<assertion>", "result": "pass | fail"}],
			"negative_control": {"sha": "<base SHA>", "result": "failed as expected | passed unexpectedly"},
			"artifacts": [{"url": "<link>", "sha256": "<hash>"}]
		}
	]
}
```

## Binding rules

- Record the clean-tree check at `head_sha` before and after each run.
- Start every transcript and recording with `git rev-parse HEAD`.
- Before posting, compare the PR head with `head_sha`. If they differ, do not post. Rerun on the new head.
- Evidence for an older head stays visible on the PR, labeled with its head, and does not count for the current one.
- Redact secrets in transcripts and recordings before posting.
