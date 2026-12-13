#!/usr/bin/env bash
set -euo pipefail
base=f4ac9664dbcd9402ef36f10030d2d74e0831918e
merged=244f4fa6c285d124347b018f8283f151edd06030
official=$(jq -er .sha ../release/iptv/official-android.json)
refs=("$base" "$merged")
if [[ "$official" != "$merged" ]]; then refs+=("$official"); fi
git add -A
git fetch --depth=1 https://github.com/NuvioMedia/NuvioMobile.git "${refs[@]}"
# Carry binary libraries and clean merges from upstream. The reviewed patch owns
# only files where beta 8 and the IPTV fork changed the same code.
patch=../release/iptv/android-beta8-merge.patch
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
