#!/usr/bin/env bash
# Saves a finished video on its own branch "video/<clip>" so it can be fetched with git.
set -euo pipefail
clip="$1"; file="$2"
d=$(mktemp -d); cp "$file" "$d/$clip.mp4"; cd "$d"
git init -q; git checkout -q -b "video/$clip"
git -c user.name="github-actions" -c user.email="github-actions@users.noreply.github.com" add . 
git -c user.name="github-actions" -c user.email="github-actions@users.noreply.github.com" commit -qm "video $clip"
git push -qf "https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPOSITORY}.git" "video/$clip"
echo "saved on branch video/$clip"
