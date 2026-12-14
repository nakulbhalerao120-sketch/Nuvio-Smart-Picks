#!/usr/bin/env bash
set -euo pipefail
state=../release/iptv/upstream-cursors.json
case "$1" in
  android) key=enhanced; base=e4cf7b58cfb98c086405de9a11ce8f03e85f5e5e; repo=luqmanfadlli/NuvioMobile-Enhanced ;;
  tv) key=tv; base=2aec00a8e3de71f717c0d75a9d90050e09e92df3; repo=NuvioMedia/NuvioTV ;;
  *) exit 2 ;;
esac
# Android beta 8 is a selective port over official beta 8. See enhanced-tv-inventory.md.
if [[ "$1" == android ]]; then git apply ../release/iptv/android-brightness.patch; fi
target=$(jq -er --arg key "$key" '.[$key].sha' "$state")
[[ "$target" != "$base" ]] || exit 0
git fetch --depth=1 "https://github.com/$repo.git" "$base" "$target"
git add -A
delta=$(mktemp)
trap 'rm -f "$delta"' EXIT
git diff --binary "$base" "$target" -- . ':(exclude).github' ':(exclude)iosApp' > "$delta"
if [[ -s "$delta" ]]; then git apply --3way "$delta"; fi
