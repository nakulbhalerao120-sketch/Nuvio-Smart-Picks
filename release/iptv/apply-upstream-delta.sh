#!/usr/bin/env bash
set -euo pipefail
state=../release/iptv/upstream-cursors.json
case "$1" in
  android) key=enhanced; base=02378b6ff053a23b0d4dd293a4d91a960ca2c9ac; repo=luqmanfadlli/NuvioMobile-Enhanced ;;
  tv) key=tv; base=2aec00a8e3de71f717c0d75a9d90050e09e92df3; repo=NuvioMedia/NuvioTV ;;
  *) exit 2 ;;
esac
target=$(jq -er --arg key "$key" '.[$key].sha' "$state")
[[ "$target" != "$base" ]] || exit 0
git fetch --depth=1 "https://github.com/$repo.git" "$base" "$target"
git add -A
delta=$(mktemp)
trap 'rm -f "$delta"' EXIT
git diff --binary "$base" "$target" -- . ':(exclude).github' ':(exclude)iosApp' > "$delta"
if [[ -s "$delta" ]]; then git apply --3way "$delta"; fi
