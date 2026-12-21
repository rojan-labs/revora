#!/usr/bin/env bash
# Creates or updates the GitHub rulesets from .github/rulesets/*.json, matched by name.
# Safe to run again. Needs the gh CLI signed in as a repository admin.
# usage: scripts/apply-rulesets.sh [owner/repo]
set -euo pipefail

repo="${1:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}"
directory="$(cd "$(dirname "$0")/.." && pwd)/.github/rulesets"

for file in "$directory"/*.json; do
  name="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["name"])' "$file")"
  id="$(gh api "repos/$repo/rulesets" --jq ".[] | select(.name == \"$name\") | .id" | head -1)"
  if [ -n "$id" ]; then
    gh api -X PUT "repos/$repo/rulesets/$id" --input "$file" --jq '"updated: " + .name'
  else
    gh api -X POST "repos/$repo/rulesets" --input "$file" --jq '"created: " + .name'
  fi
done
