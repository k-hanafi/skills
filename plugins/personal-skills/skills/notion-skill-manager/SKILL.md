---
name: |-
  notion-skill-manager
description: |-
  Use whenever Khaled says add, create, update, change, edit, fix, or improve a skill. His skills live in a Notion database, not in local files or in the GitHub repo. Follow the exact ADD or UPDATE checklist to write the skill to Notion, trigger the GitHub sync by commit, verify it in k-hanafi/skills, and report the commit and run URL.
notion_page_id: 42a89182-6e3e-815f-90da-d8dc6fb24f32
---

# notion-skill-manager

Notion is the only source of truth for Khaled's skills. Never edit installed skill files, the `k-hanafi/skills` repo, or the `plugins/` folder by hand. A sync copies Notion to GitHub, and GitHub ships to Cursor and Codex.

Pipeline: Notion Skills DB, then a sync run in `k-hanafi/notion-skills-github-sync`, then a commit in `k-hanafi/skills`, then the Cursor and Codex marketplaces.

Follow the checklists in order. Do not skip, reorder, or improvise a step. Do not ask for approval between steps: Khaled's request to add or change the skill is the approval.

## Constants

- Skills DB id: `50e24f9c-f729-4202-81e7-c92f6dcc48e4`. Data source id: `f6faf715-4fdd-4bc7-91ee-ab6df235e56e`. It sits on Khaled's Life OS page.
- DB properties: `Skill name` (title), `Description` (rich text), `Files` (files), `Tags` (multi select), `Created by` (read only).
- Leave `Tags` empty on new rows and never touch it on updates. The sync ignores it.
- The page body is the `SKILL.md` body. The frontmatter is built from `Skill name` and `Description`.
- Sync repo: `k-hanafi/notion-skills-github-sync`. Trigger file: `.sync-trigger` on `main`. Only a commit to that file on `main` starts the sync.
- Output repo: `k-hanafi/skills`. Every row lands in `plugins/personal-skills/skills/<slug>/SKILL.md`. No other plugin exists.
- Version: `plugins/personal-skills/plugin.json`. The sync adds 1 to the patch number when skill content changes and keeps it when nothing changed.
- The sync fails on purpose if the DB returns zero rows, if a row is missing from Notion's plugin listing, or if the skill count does not equal the row count. A fresh row can trip this for a minute while Notion indexes it.
- Mac gh: `/opt/homebrew/bin/gh`, authed as `k-hanafi`.
- Helper: `skill-sync.sh`, next to this `SKILL.md`. If it is missing, create it from the block at the bottom of this file and `chmod +x` it.

## Which path you are on

- Path M, Cursor agent on Khaled's Mac: Notion MCP tools (`notion-fetch`, `notion-create-pages`, `notion-update-page`) and a local shell for `skill-sync.sh`.
- Path G, Grok bot: Composio Notion account `notion_ortiga-briggs` (use `notion_vively-boom` only if the first one errors with auth), called through `COMPOSIO_MULTI_EXECUTE_TOOL`. Never use any other Notion workspace. Copy `skill-sync.sh` to `/tmp` on Khaled's Mac, run it there with Shell and the Mac `machineId` from ListMachines, and delete it after. `cursor-github` is read only and cannot trigger the sync.

Notion API token:

- Grok bots have `NOTION_API_TOKEN` on the box. Mac agents use `NOTION_API_TOKEN` from their env if it is set.
- Run `skill-sync.sh tokencheck` before any step that needs the token. If it prints anything other than `NOTION_TOKEN=ok`, do not use the token. Mac agents stop and ask Khaled for it. Grok bots continue body only and tell Khaled the token failed.

Tool map:

- List or find rows. Path M: `notion-fetch` the DB url `https://app.notion.com/p/50e24f9cf729420281e7c92f6dcc48e4` and read all row titles. Path G: `NOTION_QUERY_DATABASE_WITH_FILTER` with the DB id, `page_size` 100, following `next_cursor` until done.
- Read a body. Path M: `notion-fetch` the page. Path G: `NOTION_GET_PAGE_MARKDOWN`.
- Create a row. Path M: `notion-create-pages` with `parent: {"data_source_id": "f6faf715-4fdd-4bc7-91ee-ab6df235e56e"}` and one page with `properties` and `content`. Path G: `NOTION_INSERT_ROW_DATABASE` with the DB id and `properties: [{"name": "Skill name", "type": "title", "value": SLUG}, {"name": "Description", "type": "rich_text", "value": DESC}]`.
- Write a body. Path M: `notion-update-page` with `command: "replace_content"` and `new_str`. Path G: `NOTION_UPDATE_PAGE_MARKDOWN` with `type: "replace_content"` and `replace_content: {"new_str": BODY}`.
- Set Description. Path M: `notion-update-page` with `command: "update_properties"`. Path G: `NOTION_UPDATE_ROW_DATABASE` with `row_id` and `properties: [{"name": "Description", "type": "rich_text", "value": DESC}]`.

## Rules for every skill

Slug rules for `Skill name`:

- Lowercase ASCII letters, digits, and single hyphens only. Must match `^[a-z0-9]+(-[a-z0-9]+)*$`.
- At most 40 characters. No spaces, underscores, capitals, dots, or dashes other than the hyphen.
- The `Skill name` value is exactly the slug. It is also the folder name and the command name.

Description rules:

- One line, no newlines, at most 900 characters, no em-dashes, no emojis.
- Say what the skill does, then when to use it, with the phrases Khaled would say.

Body rules:

- Plain Markdown. No frontmatter block. Start with the first instruction line.
- Real newlines. One list item per line. Fenced code blocks for code.
- Never put a backslash before backticks, underscores, or periods. Never use HTML tags.
- Never add a `cursor-frontmatter.yml` section to the body. It would ship as literal text.
- No em-dashes, no emojis.
- No tables. Put file names, placeholders, arrows, and words with underscores inside backticks. Notion links bare file names and escapes angle brackets and underscores.

Files rules:

- If the skill needs only `SKILL.md`, attach nothing. This is the normal case.
- If the skill needs extra files (scripts, templates, folders), use the FILES procedure. It needs `NOTION_TOKEN=ok`. Without it, put each file inline in the body as a fenced block under a heading with the file name, and tell Khaled the files are inline.
- Notion stores nested folders flat as `folder__file`. Reference them in the body as `folder__file`.

FILES procedure (token path, replaces the body write steps):

1. Build a local directory `<tmp>/<slug>/` with `SKILL.md` (frontmatter `name` and `description` only, then the body) and every extra file.
2. For an update, first download every current file from `plugins/personal-skills/skills/<slug>/` in `k-hanafi/skills` into that directory, then apply the change. Remove any `notion_page_id` or `notion_version_id` lines from the frontmatter.
3. Run `skill-sync.sh upload <page-id> <tmp>/<slug>`. The row must already exist. The upload replaces the title, Description, body, and Files in one call.
4. If it exits non-zero, report the response text and stop.

## ADD checklist

1. Derive the slug from Khaled's words using the slug rules. Write the Description and the full body.
2. Run `skill-sync.sh version` and keep the output as `BEFORE_VERSION`.
3. List every row title in the DB. Keep the count as `ROWS_BEFORE`.
   - If a row has the same slug, STOP the ADD and run the UPDATE checklist on that row. Tell Khaled once: "A skill named SLUG already exists, so I am updating it."
   - Failure: if the query errors, retry once. If it still fails, report the error text and stop. Do not create anything.
4. Create the row with `Skill name` = slug and `Description` = description. Leave `Tags` and `Files` empty. No icon. Keep the page id as `PAGE_ID` and the page url.
   - Failure: on any error, list rows again. If the row exists, continue with its `PAGE_ID`. If not, report the error and stop.
5. Write the body. If the skill has extra files and `NOTION_TOKEN=ok`, run the FILES procedure instead. Otherwise use replace content on `PAGE_ID` (Path M can pass the body as `content` in step 4).
   - Failure: if the write errors, retry once, then report and stop. A row with an empty body must not be synced.
6. Read the body back and compare it to what you wrote, ignoring blank lines and leading whitespace. Outside code blocks there must be no new backslashes and no new links.
   - Failure: rewrite once. If it still differs, report both texts and stop.
7. Trigger: run `skill-sync.sh trigger <slug> add`. Keep `TRIGGER_COMMIT`, `RUN_URL`, `RESULT`.
   - Exit 0: continue.
   - Exit 4 with `HINT=notion_lag`: Notion has not indexed the row yet. Wait 60 seconds and run step 7 once more. If it fails again, report the log tail and stop.
   - Exit 4 without the hint: report the log tail and `RUN_URL`. Do not retry. Stop.
   - Exit 6 (a newer run replaced it): wait for the run printed in NOTE and use it as the result. If it fails, apply the exit 4 rules.
   - Exit 5 (still running after 12 minutes): report `RUN_URL` as still running and stop. Do not trigger again.
   - Exit 2 or 3: report the output and stop. Exit 3 after the dispatch fallback means the trigger is not wired. Say so.
8. Verify: run `skill-sync.sh verify <slug> "<first line of the body>"`. Keep `SKILLS_COMMIT_URL`, `PLUGIN_VERSION` as `AFTER_VERSION`, and `SKILL_COUNT`.
   - Pass when `VERIFY=ok`, `AFTER_VERSION` is higher than `BEFORE_VERSION`, and `SKILL_COUNT` equals `ROWS_BEFORE` + 1.
   - Otherwise report slug, `PAGE_ID`, both versions, `SKILL_COUNT`, and `RUN_URL`, and stop.
9. Report to Khaled in this shape, nothing more:
   - Added `<slug>`. Notion page: `PAGE_URL`.
   - Trigger commit: `TRIGGER_COMMIT`. Sync run: `RUN_URL` (success).
   - Skills commit: `SKILLS_COMMIT_URL`. Version: `BEFORE_VERSION` to `AFTER_VERSION`.
   - Refresh line from step 10.
10. Refresh line, because the version went up: "Cursor updates on its own from the marketplace. Codex: run `codex plugin marketplace upgrade`, then restart Codex."

## UPDATE checklist

1. Write down the exact change Khaled asked for. If he gave no concrete change, ask one question, then continue.
2. Run `skill-sync.sh version` and keep the output as `BEFORE_VERSION`.
3. Find the row whose `Skill name` equals the slug. Keep `PAGE_ID`, the page url, and the row count as `ROWS_BEFORE`.
   - If no row matches, STOP the UPDATE and run the ADD checklist. Tell Khaled once: "No skill named SLUG exists, so I am adding it."
   - If the query errors, retry once, then report and stop.
4. Read the current body and Description. Save them as `OLD_BODY` and `OLD_DESC`.
5. Build `NEW_BODY` and `NEW_DESC`. Change only what Khaled asked for. Copy every other line exactly. Apply the rules above. Never rename the skill. If Khaled asks for a rename, tell him a rename is out of scope and stop.
6. Write `NEW_BODY` with replace content on `PAGE_ID`, or run the FILES procedure if the change touches attached files. Write `NEW_DESC` only if it changed.
   - Failure: retry once. If it still errors, restore `OLD_BODY` and `OLD_DESC`, report, and stop.
7. Read the body back and compare to `OLD_BODY`, ignoring blank lines and leading whitespace. Every difference must be a line Khaled asked to change, with no new backslashes or links outside code blocks.
   - Failure: rewrite once. If it still differs, restore `OLD_BODY`, report, and stop.
8. Trigger: same as ADD step 7, with `skill-sync.sh trigger <slug> update`.
9. Verify: run `skill-sync.sh verify <slug> "<one line you changed or added>"`. If the change only removed text, use a line that must still be present.
   - Pass when `VERIFY=ok`, `AFTER_VERSION` is higher than `BEFORE_VERSION`, and `SKILL_COUNT` equals `ROWS_BEFORE`.
   - If `AFTER_VERSION` equals `BEFORE_VERSION`, nothing reached GitHub. Report it and stop.
10. Report in the ADD step 9 shape, starting with "Updated `<slug>`", plus a two line summary of what changed.
11. Refresh line, same as ADD step 10.

## Hard rules

- One trigger per skill change. Trigger again only where a step says so.
- Never wait for the hourly cron. Always trigger.
- Never delete a row, edit `Tags`, or edit rows other than the target.
- Never report success before step 8 or step 9 passes.
- Times in reports are Pacific, labeled.

## Helper source: `skill-sync.sh`

```bash
#!/usr/bin/env bash
# skill-sync.sh: deterministic helper for notion-skill-manager.
# Runs on Khaled's Mac (bash 3.2 ok). Needs gh authed as k-hanafi. No clone needed.
#   skill-sync.sh version                       print current plugin version in k-hanafi/skills
#   skill-sync.sh trigger <slug> <add|update>   commit .sync-trigger, find and watch the run
#   skill-sync.sh verify <slug> [expected-text] check the synced skill in k-hanafi/skills
#   skill-sync.sh pack <dir> <out.tar.gz>       archive a skill directory for the Notion upload API
#   skill-sync.sh upload <page-id> <dir>        POST the archive (needs NOTION_API_TOKEN)
#   skill-sync.sh tokencheck                    print NOTION_TOKEN=ok|invalid|missing
# Exit codes: 0 ok, 1 verify failed, 2 setup or commit failed, 3 no run found,
#             4 run failed, 5 watch timeout, 6 run cancelled (superseded), 7 bad input.
set -u
SYNC_REPO="k-hanafi/notion-skills-github-sync"
OUT_REPO="k-hanafi/skills"
PLUGIN_DIR="plugins/personal-skills"
GH="${GH:-/opt/homebrew/bin/gh}"
[ -x "$GH" ] || GH="$(command -v gh || true)"
POLL="${POLL:-5}"; WAIT_RUN_SECS="${WAIT_RUN_SECS:-60}"; WATCH_SECS="${WATCH_SECS:-720}"

need_gh() {
  [ -n "$GH" ] || { echo "ERROR gh not found"; exit 2; }
  "$GH" auth status >/dev/null 2>&1 || { echo "ERROR gh not authenticated"; exit 2; }
}
raw() { "$GH" api "repos/$1/contents/$2?ref=main" -H 'Accept: application/vnd.github.raw' 2>/dev/null; }

ver_of() { raw "$OUT_REPO" "$1" | sed -n 's/.*"version": *"\([^"]*\)".*/\1/p' | head -1; }
cmd_version() {
  need_gh
  v="$(ver_of "$PLUGIN_DIR/plugin.json")"
  [ -n "$v" ] || v="$(ver_of "$PLUGIN_DIR/.claude-plugin/plugin.json")"
  echo "${v:-none}"
}

find_run() { # $1 = jq-select args via gh run list; prints run id or nothing
  "$GH" run list -R "$SYNC_REPO" --workflow sync.yml "$@" --json databaseId --jq '.[0].databaseId // empty' 2>/dev/null
}

cmd_trigger() {
  slug="${1:-}"; action="${2:-}"
  case "$action" in add|update) ;; *) echo "ERROR usage: trigger <slug> <add|update>"; exit 7;; esac
  [ -n "$slug" ] || { echo "ERROR slug required"; exit 7; }
  need_gh
  sha="$("$GH" api "repos/$SYNC_REPO/contents/.sync-trigger?ref=main" --jq .sha 2>/dev/null || true)"
  old=""
  [ -n "$sha" ] && old="$(raw "$SYNC_REPO" .sync-trigger || true)"
  [ -n "$old" ] || old="# Push a commit that changes this file to run the sync."
  stamp="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  new="$(printf '%s\n' "$old" | grep -v '^last:')
last: $stamp $action $slug ($$)"
  b64="$(printf '%s\n' "$new" | base64 | tr -d '\n')"
  args=(-X PUT "repos/$SYNC_REPO/contents/.sync-trigger" -f "message=sync trigger: $action $slug" -f "content=$b64" -f branch=main)
  [ -n "$sha" ] && args+=(-f "sha=$sha")
  trig="$("$GH" api "${args[@]}" --jq .commit.sha 2>&1)" || { echo "ERROR trigger commit failed: $trig"; exit 2; }
  echo "TRIGGER_COMMIT=$trig"

  run=""; waited=0
  while [ "$waited" -lt "$WAIT_RUN_SECS" ]; do
    run="$(find_run --commit "$trig")"; [ -n "$run" ] && break
    sleep "$POLL"; waited=$((waited + POLL))
  done
  if [ -z "$run" ]; then
    echo "WARN no push run appeared in ${WAIT_RUN_SECS}s; using one workflow_dispatch fallback"
    start="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
    "$GH" workflow run sync.yml -R "$SYNC_REPO" >/dev/null 2>&1 || { echo "ERROR dispatch failed"; exit 3; }
    waited=0
    while [ "$waited" -lt "$WAIT_RUN_SECS" ]; do
      run="$("$GH" run list -R "$SYNC_REPO" --workflow sync.yml --event workflow_dispatch --json databaseId,createdAt --jq "map(select(.createdAt >= \"$start\")) | .[0].databaseId // empty" 2>/dev/null)"
      [ -n "$run" ] && break
      sleep "$POLL"; waited=$((waited + POLL))
    done
    [ -n "$run" ] || { echo "ERROR no run found"; echo "RESULT=no_run"; exit 3; }
  fi
  echo "RUN_ID=$run"
  echo "RUN_URL=$("$GH" run view "$run" -R "$SYNC_REPO" --json url --jq .url 2>/dev/null)"

  elapsed=0; st=""
  while [ "$elapsed" -lt "$WATCH_SECS" ]; do
    st="$("$GH" run view "$run" -R "$SYNC_REPO" --json status,conclusion --jq '.status + " " + (.conclusion // "")' 2>/dev/null)"
    case "$st" in completed*) break;; esac
    sleep "$POLL"; elapsed=$((elapsed + POLL))
  done
  case "$st" in
    "completed success") echo "RESULT=success"; exit 0;;
    "completed cancelled") echo "RESULT=cancelled"; echo "NOTE superseded by a newer run; watch: $("$GH" run list -R "$SYNC_REPO" --workflow sync.yml -L 1 --json url --jq '.[0].url')"; exit 6;;
    completed*) echo "RESULT=failure ($st)"
      log="$("$GH" run view "$run" -R "$SYNC_REPO" --log-failed 2>&1 | tail -80)"
      printf '%s\n' "$log"
      if printf '%s' "$log" | grep -qE 'not in the Notion plugins listing yet|after merge \(one per data source row\)'; then echo "HINT=notion_lag"; fi
      exit 4;;
    *) echo "RESULT=timeout (last status: $st)"; exit 5;;
  esac
}

cmd_verify() {
  slug="${1:-}"; expect="${2:-}"
  [ -n "$slug" ] || { echo "ERROR slug required"; exit 7; }
  need_gh
  path="$PLUGIN_DIR/skills/$slug/SKILL.md"
  body="$(raw "$OUT_REPO" "$path")"
  [ -n "$body" ] || { echo "VERIFY=missing $path"; exit 1; }
  echo "SKILL_PATH=$path"
  echo "PLUGIN_VERSION=$(cmd_version)"
  "$GH" api "repos/$OUT_REPO/commits?path=$PLUGIN_DIR&per_page=1" --jq '"SKILLS_COMMIT=" + .[0].sha + "\nSKILLS_COMMIT_URL=" + .[0].html_url + "\nSKILLS_COMMIT_DATE_UTC=" + .[0].commit.committer.date'
  echo "SKILL_COUNT=$("$GH" api "repos/$OUT_REPO/contents/$PLUGIN_DIR/skills?ref=main" --jq length 2>/dev/null)"
  if [ -n "$expect" ] && ! printf '%s' "$body" | grep -qF -- "$expect"; then
    echo "VERIFY=text_not_found: $expect"; exit 1
  fi
  echo "VERIFY=ok"
}

cmd_pack() {
  dir="${1:-}"; out="${2:-}"
  [ -f "$dir/SKILL.md" ] || { echo "ERROR $dir/SKILL.md missing"; exit 7; }
  head -1 "$dir/SKILL.md" | grep -q '^---$' || { echo "ERROR SKILL.md needs frontmatter"; exit 7; }
  grep -q '^name:' "$dir/SKILL.md" && grep -q '^description:' "$dir/SKILL.md" || { echo "ERROR frontmatter needs name and description"; exit 7; }
  [ -n "$out" ] || { echo "ERROR out path required"; exit 7; }
  COPYFILE_DISABLE=1 tar -czf "$out" --exclude='.DS_Store' -C "$dir" . && echo "PACKED=$out"
}

cmd_upload() {
  page="${1:-}"; dir="${2:-}"
  [ -n "${NOTION_API_TOKEN:-}" ] || { echo "ERROR NOTION_API_TOKEN not set; cannot attach files"; exit 7; }
  [ -n "$page" ] && [ -n "$dir" ] || { echo "ERROR usage: upload <page-id> <dir>"; exit 7; }
  tmpd="$(mktemp -d)"; tmp="$tmpd/skill.tar.gz"
  cmd_pack "$dir" "$tmp" || exit 7
  resp="$(curl -sS -X POST "https://api.notion.com/v1/ai/skills/$page/upload" \
    -H "Authorization: Bearer $NOTION_API_TOKEN" -H "Notion-Version: 2026-12-01" \
    -F "file=@$tmp;type=application/gzip")"
  rm -rf "$tmpd"
  echo "$resp"
  printf '%s' "$resp" | grep -q "\"version_id\"" || { echo "ERROR upload response has no version_id"; exit 2; }
}

cmd_tokencheck() {
  [ -n "${NOTION_API_TOKEN:-}" ] || { echo "NOTION_TOKEN=missing"; exit 7; }
  code="$(curl -sS -o /dev/null -w '%{http_code}' https://api.notion.com/v1/users/me \
    -H "Authorization: Bearer $NOTION_API_TOKEN" -H "Notion-Version: 2026-12-01")"
  if [ "$code" = "200" ]; then echo "NOTION_TOKEN=ok"; else echo "NOTION_TOKEN=invalid ($code)"; exit 7; fi
}

case "${1:-}" in
  tokencheck) shift; cmd_tokencheck "$@";;
  version) shift; cmd_version "$@";;
  trigger) shift; cmd_trigger "$@";;
  verify) shift; cmd_verify "$@";;
  pack) shift; cmd_pack "$@";;
  upload) shift; cmd_upload "$@";;
  *) sed -n '2,13p' "$0"; exit 7;;
esac
```
