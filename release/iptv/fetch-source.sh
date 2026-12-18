#!/usr/bin/env bash
set -eu
# Retry pinned source downloads only. Keep checkout, patch and signing failures fatal.
for delay in 10 30 60; do
  if git -c http.version=HTTP/1.1 fetch --depth=1 "$@"; then
    exit 0
  fi
  echo "Source fetch failed. Retrying in ${delay}s." >&2
  sleep "$delay"
done
exec git fetch --depth=1 "$@"
