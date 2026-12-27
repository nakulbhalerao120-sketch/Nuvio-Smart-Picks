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
# Enhanced beta 12 duplicates official sync and player changes with unresolved
# merge conflicts. Keep the last reviewed Enhanced base for this exact revision.
if [[ "$1" == android && "$target" == 266a9aa114a5a4fa88daa9b484efb6bbb1e55c00 ]]; then
  echo "Enhanced beta 12 pending manual integration. Using reviewed beta 11 ports."
  target=$base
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
[[ "$target" != "$base" ]] || exit 0
bash ../release/iptv/fetch-source.sh "https://github.com/$repo.git" "$base" "$target"
git add -A
delta=$(mktemp)
trap 'rm -f "$delta"' EXIT
git diff --binary "$base" "$target" -- . ':(exclude).github' ':(exclude)iosApp' > "$delta"
if [[ -s "$delta" ]] && ! git apply --3way "$delta"; then
  [[ "$1" == tv && "$base" == 7a344a8fba3ab136e3afb1d7795bf1bfbf189de7 &&
     "$target" == 29184842c62eedffd60082ff250f060303b7492e ]] || exit 1
  test "$(git diff --name-only --diff-filter=U | wc -l)" -eq 4
  git apply ../release/iptv/tv-ten.resolve
  if git diff --name-only --diff-filter=U -z | xargs -0 grep -nE '^(<<<<<<< |=======|>>>>>>> )'; then exit 1; fi
  git add -A
fi
