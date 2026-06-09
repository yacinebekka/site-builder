#!/usr/bin/env bash
# publish.sh — build the site and sync it into the yacinebekka.github.io repo.
#
# Usage:
#   ./publish.sh [path-to-yacinebekka.github.io]
#
# Default target: ../yacinebekka.github.io (assumes the two repos sit next to
# each other on disk). Adjust SITE_REPO if your layout is different.
set -euo pipefail

BUILDER_DIR="$(cd "$(dirname "$0")" && pwd)"
SITE_REPO="${1:-${BUILDER_DIR}/../yacinebekka.github.io}"

if [[ ! -d "$SITE_REPO/.git" ]]; then
  echo "Error: $SITE_REPO is not a git repo. Clone yacinebekka/yacinebekka.github.io first."
  exit 1
fi

# Build
cd "$BUILDER_DIR"
python build.py

# Sync the built output into the deploy repo (keep its .git intact)
rsync -a --delete \
  --exclude '.git/' \
  --exclude '.nojekyll' \
  --exclude 'README.md' \
  "$BUILDER_DIR/_site/" "$SITE_REPO/"

# Ensure those two stay
touch "$SITE_REPO/.nojekyll"

cd "$SITE_REPO"
git add -A
if git diff --cached --quiet; then
  echo "No changes to publish."
  exit 0
fi
git status --short
echo
echo "Review the diff above, then commit + push from $SITE_REPO:"
echo "  git -C $SITE_REPO commit -m 'Publish site update' && git -C $SITE_REPO push"
