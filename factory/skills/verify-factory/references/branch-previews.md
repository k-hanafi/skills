# Branch previews

Every feature branch gets its own preview deployment. Verify tests a web app PR on the deployment of its own branch. It does not use a local server, a shared long-lived branch, or another PR's deployment.

## Find the URL

Take the URL from the PR itself: its comments, its checks, or its deployment status. Then confirm that the deployed commit equals the PR head. Record the URL and the commit in the run plan and under the `git rev-parse HEAD` line of each transcript.

| Host | Where the preview comes from | Where to look |
|---|---|---|
| Cloudflare (every app except the marketing website and Breadth) | Workers Builds runs `wrangler preview` for the branch. That gives a stable preview URL for the branch and a URL for each deployment. | The Workers Builds comment and check on the PR. |
| Vercel (the marketing website and Breadth) | The branch's Vercel preview deployment. | The Vercel comment, the check, or the deployment status on the PR. |

Use the deployment URL that matches the head when the stable branch URL points at a newer commit. Do not use `wrangler versions upload --preview-alias` URLs. Cloudflare says those aliased versions run against production resources.

## When there is no preview

If the branch has no preview deployment, or the deployment was not built from the PR head, stop and report that. Say which check or comment is missing. Do not fall back to a local server, to production, or to another deployment.

## Data

A preview may share the production database. A Cloudflare preview can have its own resources, such as its own D1 database, once the repository sets that up. Until the repository does, flag every verification step that writes during a live check, and get the user's approval before it runs.
