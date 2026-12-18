#!/usr/bin/env bash
set -euo pipefail
base=244f4fa6c285d124347b018f8283f151edd06030
merged=8f68717f403473ad4fd776fcf713b491f4370df8
official=$(jq -er .sha ../release/iptv/official-android.json)
git cat-file -e "$merged^{commit}" 2>/dev/null || bash ../release/iptv/fetch-source.sh https://github.com/NuvioMedia/NuvioMobile.git "$merged"
git add -A
patch=../release/iptv/android-beta9-merge.patch
skip=()
while IFS=$'\t' read -r added deleted file; do
  skip+=(":(exclude,literal)$file")
done < <(git apply --numstat "$patch")
delta=$(mktemp)
trap 'rm -f "$delta"' EXIT
paths=(composeApp androidApp gradle build.gradle.kts settings.gradle.kts)
git diff --binary "$base" "$merged" -- "${paths[@]}" "${skip[@]}" > "$delta"
git apply --3way "$delta"
git apply --index "$patch"
if [[ "$official" != "$merged" ]]; then
  git diff --binary "$merged" "$official" -- "${paths[@]}" > "$delta"
  if [[ -s "$delta" ]]; then git apply --3way "$delta"; fi
fi
