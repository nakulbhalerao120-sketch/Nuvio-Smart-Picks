#!/usr/bin/env bash
set -euo pipefail
base=244f4fa6c285d124347b018f8283f151edd06030
merged=8f68717f403473ad4fd776fcf713b491f4370df8
official=$(jq -er .sha ../release/iptv/official-android.json)
# The reviewed beta 13 delta applies after custom player and details patches.
if [[ "$official" == 3ec3d60b1756d27b3a0105574f0e219e8e67fb50 ]]; then official=a0c3c417f9e158f8077fb9f2a5c59a0d9829d6ca; fi
git cat-file -e "$official^{commit}" 2>/dev/null || bash ../release/iptv/fetch-source.sh https://github.com/NuvioMedia/NuvioMobile.git "$official"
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
ten=94be015af2a91823c277a7ead3ff294dbad1d4f3
if [[ "$official" != "$merged" ]]; then
  git cat-file -e "$ten^{commit}" 2>/dev/null || bash ../release/iptv/fetch-source.sh https://github.com/NuvioMedia/NuvioMobile.git "$ten"
  # Beta 10 and Live TV both appended translations before the closing tag.
  resources=composeApp/src/commonMain/composeResources
  git diff --binary "$merged" "$ten" -- "${paths[@]}" \
    ":(exclude,literal)$resources/values-it/strings.xml" \
    ":(exclude,literal)$resources/values-vi/strings.xml" > "$delta"
  git apply --3way "$delta"
  git apply --index ../release/iptv/android-beta10-strings.patch
  merged=$ten
fi
if [[ "$official" != "$merged" ]]; then
  git diff --binary "$merged" "$official" -- "${paths[@]}" > "$delta"
  if [[ -s "$delta" ]] && ! git apply --3way "$delta"; then
    if [[ "$official" == a0c3c417f9e158f8077fb9f2a5c59a0d9829d6ca ]]; then
      test "$(git diff --name-only --diff-filter=U | wc -l)" -eq 8
      git apply ../release/iptv/android-twelve.resolve
    else
      [[ "$official" == fac7ce0a23330177d83870b7e7c062a7c99fa27c ]] || exit 1
      test "$(git diff --name-only --diff-filter=U | wc -l)" -eq 4
      git apply ../release/iptv/android-eleven.resolve
    fi
    if git diff --name-only --diff-filter=U -z | xargs -0 grep -nE '^(<<<<<<< |=======|>>>>>>> )'; then exit 1; fi
    git add -A
  fi
fi
