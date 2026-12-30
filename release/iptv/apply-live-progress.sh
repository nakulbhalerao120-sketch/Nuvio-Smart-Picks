#!/usr/bin/env bash
set -euo pipefail
git apply ../release/iptv/android-live-progress.patch
# Official player changes can shift the surrounding session arguments.
file=composeApp/src/commonMain/kotlin/com/nuvio/app/features/watchprogress/WatchProgressRepository.kt
old='session.contentType == LiveTvWatchProgressType || session.parentMetaType == LiveTvWatchProgressType'
test "$(grep -Fc "$old" "$file")" = 1
sed -i 's/session\.contentType == LiveTvWatchProgressType || session\.parentMetaType == LiveTvWatchProgressType/session.contentType.isLiveTvContentType() || session.parentMetaType.isLiveTvContentType()/' "$file"
grep -Fq 'session.contentType.isLiveTvContentType() || session.parentMetaType.isLiveTvContentType()' "$file"
