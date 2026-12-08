# Evidence manifest

Verify publishes one manifest for each tested head. The manifest is what binds the evidence to a commit.

## Where evidence lives

In v1, evidence is PR artifacts plus one manifest comment on the PR.

- Post screenshots, videos, and logs as artifacts on the PR. In Cursor, that is the cloud agent's artifacts with **Post artifacts to GitHub** turned on in the Cloud Agents dashboard. In another harness, attach files to the PR in the way the host supports.
- Keep one comment on the PR with the manifest and the links. Edit it in place after each run.
- Start that comment with the line `<!-- factory-evidence -->`. Put the `evidence.json` in a fenced `json` code block in the same comment. A link to an `evidence.json` file also works. The repository's `factory-verification` check reads it. It passes only when `head_sha` equals the PR head and every row is `passed`, or `pending` with a `reason`.
- One PR per spec. The `factory-verification` check fails a spec-linked PR when another open or merged PR links the same spec, unless the PR body says `split: approved - <dependency>` or the manifest sets `split` to `approved` and names the `split_dependency`. In an approved split, each PR's manifest carries only that PR's rows.
- Verify updates the PR body after it posts the comment. That edit starts the check again. If the check stays red, rerun it.
- Do not commit evidence to the PR branch. A new commit would change the head the evidence is meant to prove.

## Video links

Link each video from its row in the PR's `## Verification` section and from that row's `artifacts` in `evidence.json`. Use a link that the user and anyone on the user's Cursor team can open. Never use a VM path such as `/opt/cursor/artifacts/...`, because nobody outside the VM can open it.

- **Video link.** With Post artifacts to GitHub on, the cloud agent embeds the video in the PR description with a long, unguessable URL that opens without sign-in. Use that URL. On an Origin PR, the video uploads as a PR attachment and plays on the PR page. Use that attachment.
- **Agent link.** Also link the verifier's run, `https://cursor.com/agents/<agent id>`. Members of the Cursor team the agent ran under can open it and its videos, once they connect a source control account with access to the repository.
- **Team-only share.** When the video must not be public, a person opens it at cursor.com/agents and chooses Share, then Team only. Teammates sign in to Cursor to view it. Anyone with the link makes it public.

Not confirmed in Cursor's docs as of December 2026: the exact form of a share link, and whether an agent can create a Team only share without a person clicking Share. The GitHub-embedded URL is public to anyone who has it, so redact secrets and client data before the video is posted.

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
	"split": "<omit, or approved when the spec lists an approved split>",
	"split_dependency": "<the deploy-order dependency, required when split is approved>",
	"runner": "<agent id or session>, separate | same-session",
	"started_at": "<time with its zone>",
	"rows": [
		{
			"id": "V1",
			"status": "passed | pending | failed | blocked | untested",
			"reason": "<required when pending, such as awaiting the user to accept a watch row>",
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
- A row is `pending` only when it waits on something outside Verify, such as a `watch` row that is awaiting acceptance. Give the cause in `reason`. A `pending` row does not meet the merge bar. It only lets the `factory-verification` check pass while the user decides.
