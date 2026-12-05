#!/usr/bin/env bash
# Install Khaled's skills into a Codex cloud environment.
#
# Paste this into the environment's setup script on chatgpt.com/codex, or run it
# from there with curl. Codex reads skills from ~/.agents/skills, and the setup
# script is the only step with internet access and secrets.
#
# Needs one secret: SKILLS_GITHUB_TOKEN, a fine-grained token with read access
# to the contents of k-hanafi/skills.
set -euo pipefail

: "${SKILLS_GITHUB_TOKEN:?Add SKILLS_GITHUB_TOKEN to the environment secrets}"
REPO="${SKILLS_REPO:-k-hanafi/skills}"
REF="${SKILLS_REF:-main}"
SRC="$HOME/.cache/skills-repo"
DEST="$HOME/.agents/skills"

rm -rf "$SRC"
git clone --quiet --depth 1 --branch "$REF" \
	"https://x-access-token:${SKILLS_GITHUB_TOKEN}@github.com/${REPO}.git" "$SRC"

mkdir -p "$DEST"
count=0
for skill in "$SRC"/plugins/*/skills/*/; do
	name="$(basename "$skill")"
	rm -rf "${DEST:?}/$name"
	cp -R "$skill" "$DEST/$name"
	count=$((count + 1))
done
rm -rf "$SRC"
echo "Installed $count skills from $REPO@$REF into $DEST"
