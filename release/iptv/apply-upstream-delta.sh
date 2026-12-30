#!/usr/bin/env bash
set -euo pipefail
state=../release/iptv/upstream-cursors.json
case "$1" in
  android) key=enhanced; base=e4cf7b58cfb98c086405de9a11ce8f03e85f5e5e; repo=luqmanfadlli/NuvioMobile-Enhanced ;;
  tv) key=tv; base=2aec00a8e3de71f717c0d75a9d90050e09e92df3; repo=NuvioMedia/NuvioTV ;;
  *) exit 2 ;;
esac
# Official beta 9 includes the brightness feature. See enhanced-tv-inventory.md.
if [[ "$1" == android ]]; then
  bash ../release/iptv/apply-mobile-beta9.sh
  # Enhanced beta 9 merged official cmp-rewrite again. Apply reviewed ports
  # against our existing official merge. Track unported features separately.
  git apply ../release/iptv/android-enhanced-nine.patch
  # Enhanced beta 10 merges official beta 10, already applied above.
  # Keep the reviewed ports separate from the delta for subsequent tags.
  git apply ../release/iptv/android-enhanced-ten.patch
  # Enhanced 54630d1a adapted for the official provider-specific sync branch.
  git apply ../release/iptv/android-series-history.patch
  # Enhanced beta 11 includes the official changes already merged above.
  # Carry reviewed Enhanced ports separately from future deltas.
  base=fd846a84f6f21347d92a9b9cb7ccd515ebd256a6
fi
target=$(jq -er --arg key "$key" '.[$key].sha' "$state")
# Official mobile beta 12 is already merged by apply-mobile-beta9.sh.
# Enhanced's Android-specific privacy port runs after the custom player patches.
if [[ "$1" == android ]]; then
  if [[ "$target" == "$base" ]]; then exit 0; fi
  base=266a9aa114a5a4fa88daa9b484efb6bbb1e55c00
  if [[ "$target" == "$base" ]]; then exit 0; fi
  # Enhanced 13 overlaps our native Live TV fork. See enhanced-tv-inventory.md.
  base=e4b7904f6208b815dbe183c8e11ca1d543bee23e
  if [[ "$target" == "$base" ]]; then exit 0; fi
  # Stable SportsHub uses a different player and catalog. Port matching after native sports patches.
  base=1b8dea1b64499461065802e9b5dade382853a578
fi
if [[ "$1" == tv ]]; then
  seven=0beceefaaf0e091240f6d3b08933cc11cb406654
  bash ../release/iptv/fetch-source.sh "https://github.com/$repo.git" "$base" "$seven"
  git add -A
  git diff --binary "$base" "$seven" -- . ':(exclude).github' ':(exclude)iosApp' > ../tv-seven.diff
  if ! git apply --3way ../tv-seven.diff; then
    # Resolve only reviewed conflict blocks on this pinned upgrade.
    test "$(git diff --name-only --diff-filter=U | wc -l)" -eq 22
    git apply ../release/iptv/tv-seven.resolve
    if git diff --name-only --diff-filter=U -z | xargs -0 grep -nE '^(<<<<<<< |=======|>>>>>>> )'; then exit 1; fi
    git add -A
  fi
  git diff --quiet --diff-filter=U
  git apply ../release/iptv/tv-seven-compat.patch
  git apply ../release/iptv/tv-seven-tests.patch
  eight=e52632387e4f3895beaa46cecb34d7741fa301d8
  if [[ "$target" != "$seven" ]]; then
    bash ../release/iptv/fetch-source.sh "https://github.com/$repo.git" "$eight"
    git add -A
    # This pinned Gradle delta changes only versionCode and versionName.
    # Our rewind flag immediately follows those lines, changing trailing context.
    git diff -U0 "$seven" "$eight" -- app/build.gradle.kts | git apply --index --unidiff-zero
    grep -q 'versionName = "1.2.0-beta.8"' app/build.gradle.kts
    grep -q 'FAST_TS_REWIND' app/build.gradle.kts
    git diff --binary "$seven" "$eight" -- . ':(exclude).github' ':(exclude)iosApp' ':(exclude)app/build.gradle.kts' | git apply --3way
    base=$eight
    nine=7a344a8fba3ab136e3afb1d7795bf1bfbf189de7
    if [[ "$target" != "$eight" ]]; then
      bash ../release/iptv/fetch-source.sh "https://github.com/$repo.git" "$nine"
      git add -A
      git diff --binary "$eight" "$nine" -- . ':(exclude).github' ':(exclude)iosApp' > ../tv-nine.diff
      if ! git apply --3way ../tv-nine.diff; then
        test "$(git diff --name-only --diff-filter=U | wc -l)" -eq 9
        git apply ../release/iptv/tv-nine.resolve
        if git diff --name-only --diff-filter=U -z | xargs -0 grep -nE '^(<<<<<<< |=======|>>>>>>> )'; then exit 1; fi
        git add -A
      fi
      git diff --quiet --diff-filter=U
      base=$nine
    fi
  else
    base=$seven
  fi
fi
# Replay reviewed TV releases in sequence. A later release cannot silently
# replace an intermediate merge resolution or use its conflict policy.
delta=$(mktemp)
trap 'rm -f "$delta"' EXIT
apply_delta() {
  local next=$1 resolution=${2:-} count=${3:-0}
  bash ../release/iptv/fetch-source.sh "https://github.com/$repo.git" "$base" "$next"
  git add -A
  git diff --binary "$base" "$next" -- . ':(exclude).github' ':(exclude)iosApp' > "$delta"
  if [[ -s "$delta" ]] && ! git apply --3way "$delta"; then
    local actual
    actual=$(git diff --name-only --diff-filter=U | wc -l)
    if [[ -z "$resolution" || "$actual" -ne "$count" ]]; then
      echo "::error::Unreviewed upstream merge $base to $next ($actual conflicts)"
      git diff --name-only --diff-filter=U
      return 1
    fi
    git apply "../release/iptv/$resolution"
    if git diff --name-only --diff-filter=U -z | xargs -0 -r grep -nE '^(<<<<<<< |=======|>>>>>>> )'; then return 1; fi
    git add -A
  fi
  git diff --quiet --diff-filter=U
  base=$next
}
[[ "$target" != "$base" ]] || exit 0
if [[ "$1" == tv ]]; then
  apply_delta 29184842c62eedffd60082ff250f060303b7492e tv-ten.resolve 4
  [[ "$target" != "$base" ]] || exit 0
  apply_delta 9d4714d8791331c3f79a954c35aed888def9a1f9 tv-eleven.resolve 5
fi
if [[ "$target" != "$base" ]]; then apply_delta "$target"; fi
