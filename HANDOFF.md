# Nuvio Smart Picks · project handoff

**Checkpoint 31 December 2026 UTC.** Read [AGENTS.md](AGENTS.md), the [feature-by-feature inventory](release/iptv/enhanced-tv-inventory.md) including its later corrections, and [172 merged PRs through #183](HISTORY.md). Newer owner decisions take priority. A new assistant must refresh this snapshot from GitHub before changing anything.

## Where work stopped

The Enhanced integration started in [#10](https://github.com/nakulbhalerao120-sketch/Nuvio-Smart-Picks/pull/10) and merged long ago. The last implementation branch was integration/sports-player-finish, merged in #183. Start from current main unless a newer active branch already owns the work. Old draft #6 was separate. Do not revive or overwrite it automatically.

[Main run 52931322737](https://github.com/nakulbhalerao120-sketch/Nuvio-Smart-Picks/actions/runs/52931322737) built both targets and passed selected tests, signing, upgrade verification and publication at 09:05:17 UTC on 31 December. Both releases targeted `3dd10fc0d69122bb6ba35c593543b188d163933e`. A later sports data commit dfcae48 was the head at documentation time. Data and docs commits can advance main independently of APKs.

| Platform | Verified release | APK upload UTC |
|---|---|---|
| Mobile, version code 365 | [1.1.0-beta.208](https://github.com/nakulbhalerao120-sketch/Nuvio-Smart-Picks/releases/tag/auto-1.1.0-beta.208) | 09:04:53 |
| Fire Stick, armeabi-v7a | [1.2.0-beta.11.tv.1285](https://github.com/nakulbhalerao120-sketch/Nuvio-Smart-Picks/releases/tag/tv-v1.2.0-beta.11.tv.1285) | 09:04:59 |

**Next priority is a stability and optimization pass.** This was proposed, with no physical device results yet. Keep it separate from optional new features. No measured RAM, heat, frame pacing or startup claims can be made from CI. The prior chat's private recordings do not transfer with this repository.

## How the apps are built

This repository assembles native Kotlin projects from pinned upstreams and ordered patches. Follow [native-iptv.yml](.github/workflows/native-iptv.yml) for the exact base SHAs, CMake, JDK 17, target tasks, test filters and apply order. Android uses homelessbrian/NuvioPlusIPTV-Mobile and TV uses homelessbrian/NuvioPlusIPTV. Recreate each in a separate disposable checkout. Persist changes as compatible patches or checked scripts under release/iptv and wire them into the workflow. Editing a temporary upstream checkout alone loses work.

- Compare every UI change with [NuvioMobile-Enhanced](https://github.com/luqmanfadlli/NuvioMobile-Enhanced) first. Record the file, tag or SHA, adaptation and tests. Reuse its real components, icon family, spacing, typography, hierarchy and placement. Preserve license notices and custom features. Adapt to native TV focus and Fire Stick performance.
- [Mobile pin](release/iptv/official-android.json) was beta 13, [other cursors](release/iptv/upstream-cursors.json) Enhanced 1.1.0 and TV beta 11. A cursor can mark a selective comparison base. Check the diff and actual wired patches before claiming parity. Broad imports previously collided with native SportsHub, Live TV and toolbar code.
- [Upstream updater](release/advance-upstreams.py), [TV UI guard](release/check-tv-ui.py), [XML validation](release/validate-xml-resources.py) and the workflow test selections are release safeguards. Keep signing identity, application IDs, version monotonicity, D1 access checks, playlist sync, guide services and release assets intact. Never put credentials, private playlist links, tokens or signing material in code, docs or logs.

## What to preserve

This is the working map. Earlier inventory entries may describe partial versions. Check the newer PR before reintroducing a removed control.

| Area | Implemented work, owner decisions and boundaries |
|---|---|
| Home and design | Hero trailers with sound/delay preferences, card layouts, smart framing, gradients, accent underlines, wallpaper, adaptive poster grids, artwork and title options. Enhanced Glass is **mobile only**, including future updates. Exclude its code, settings and effects from TV. Keep AFT sidebar blur disabled. |
| Startup and resume | Extended cinematic Nakul launch credit with background loading. Previous Fire Stick builds could hang before profiles. Continue Watching bounds cloud waits to 900 ms with a local fallback and 4 s otherwise, including queue time. TV avoids extra matching work on exact selection. |
| Modern players | libmpv is the owner's preferred player. Maintain ExoPlayer/Media3 too. Keep new controls out of legacy. Prioritize CC, audio and aspect ahead of extras. Up to 15 contextual actions, separate one-click icons, phone labels and TV focus names. Keep Watch Party, Skip Intro and Anime4K shortcuts out of this row. Do not delete underlying functionality solely to hide shortcuts. |
| Playback | Night audio, boost, picture presets, stretch/fill behavior, quality and stream info, seek gestures/remote, thumbnails, PiP where supported, private viewing, watch thresholds and recommendations. End of episode follows 90 min on episodic timers without changing saved autoplay. Preserve saved aspect choices. |
| Decoding and recovery | AFT MediaCodec copy-back mitigation for the green band, manual override, libmpv stretch via keepaspect, Media3 color handling for BT.709/2020. Tunneling can bypass processing. Stall watchdog counts incremental cache progress, bounds surface loss and guards against engine loops. Visual output still needs testing. |
| Subtitles | Per-device styles, custom fonts, transparency, line backgrounds, shadows, outline blur, punctuation fixes, local tracks and sync by ear. Keep ASS composition, language and accessibility choices. |
| Details and search | Integrated episode search, episode progress, action icons, related View All grid, collection rows, original titles, season scores and episode downloads. TV follows mobile section order with native focus. Search requires deliberate Select, including episode and live search. Verify every field. |
| Money | TMDB budget and worldwide revenue converted to estimated INR crore using daily cached Frankfurter rates and offline fallback. Refresh on the next request after 24 hours. Never label revenue as verified worldwide net or promise a daily source update. |
| Sources and history | Pinned sources, search, smart sorting, ranking by device, audio preferences, auto-selection and resume. Preserve live/event exclusions in watch progress, private viewing, profile boundaries, offline playback and parental locks. |
| Downloads | Downloaded Home rows, folders, document picker, transfer controls and target episode selection. Phone folder icon beside download, grouped switches inside download settings. Keep both toggles off the TV Downloads page. Verify persisted document access separately from Fire OS media and all-files grants. |
| Library and profiles | Calendar, profile artwork, history, Insights/Watch Stats, time mix, genre and library breakdown, tracking and update history. Preserve real profile data, empty states and matching icons. Avoid duplicate account shortcuts. Public AniList and PublicMetaDB browsing have limits. Re-audit account sync, WeTrakr and partial Insights before promising them. |
| Live TV | M3U, Xtream, Stalker, guide caching and offsets, search, favorites, recently watched, per-profile last group, channel backups and playlist sync. Guide rows depend on a matching provider EPG and time window. Check missing data separately from rendering failures. |
| Sports | Native match details, alternate channels, highlights, cricket windows, wrestling, add-on catalog persistence and finished-game replay search. Android scoreboard opens Match Center and swap opens Backups. TV has Game panel and Right twice for alternatives. #183 prioritizes eligible game feeds and skips duplicate failed mobile direct feeds while retaining different headers/DRM and portal resolution. TV already filters direct aliases. |

Enhanced removed Discord Rich Presence in f9e29bad45 over personal-token login. Keep it excluded. Review platform-only features for applicability. Do not assume every historical request or upstream feature shipped.

## Next stability pass

1. Install a signed upgrade over the previous build on a phone and an actual Fire Stick. Record device model, OS, builds and player. Check retained profiles, preferences and downloads. Time cold launch to usable profiles/home online and offline, plus warm resume and repeated back/foreground. A logo hang before profile selection is a release blocker.
2. Time Continue Watching to first frame for movies and episodes with local history, slow cloud, unavailable source and offline. Confirm correct profile, episode and saved position. Compare with the same device and source before the change.
3. Use the same authorized test clips on both engines. Cover HLS, direct files, SDR/HDR where supported, subtitles, different aspect ratios, seek, end timer and network interruption. Check green band, full progress bar at launch, infinite retry, crash, audio sync and actual visible changes for every picture preset. Record tunneling and decoder state. Compare output with controls hidden.
4. Run sustained playback and repeated source switches. Capture memory trend, CPU, frame drops, thermal state and buffering before and after. Use Android Studio or authorized adb dumpsys meminfo, cpuinfo, gfxinfo and thermalservice where supported. Redact device identifiers, URLs and account data. Document unsupported counters.
5. Navigate by D-pad only. Focus each search box without opening the keyboard, then Select once. Reach series View All and return, test season ratings, labels, episode download, folder access after restart, remote focus and text clipping. On phone check landscape, small screens, grid overlap and settings placement.
6. Test an empty profile, real history, profile switch, deleted history, disconnected providers, missing EPG, blocked channels and stale sports caches. Verify duplicate feeds exhaust cleanly, alternatives respect locks and failure never fabricates watched titles or genre statistics.
7. Record expected vs observed, reproducible steps and evidence per device. Fix one measured regression at a time, add a regression test and retest. If hardware is unavailable, finish source and CI checks, mark hardware rows blocked and report exactly which evidence is missing.

## Schedules and resumption

GitHub Actions schedules are in UTC and can be delayed. Verify current YAML and actual runs.

| Automation | Trigger and purpose |
|---|---|
| [Official and Enhanced sync](.github/workflows/sync-official.yml) | `7,37 * * * *` and after a successful same-repository main native workflow, plus manual dispatch. Check the updater, resulting commit and build before starting another update. |
| [Sports listings](.github/workflows/sports-highlights.yml) | `12,42 * * * *` refreshes public sports data. A data commit alone does not reset release timing. |
| [Native integration](.github/workflows/native-iptv.yml) | Manual dispatch or matching pushes to configured branches. Main changes under release/iptv or this workflow can launch a build. Keep documentation-only updates at root. Separate recipe and TV beta workflows are not the normal dual-app release path. |
| External AI recovery task, “Resume the Nuvio Enhanced integration” | Chat-based recovery when capacity returns. Its enabled state and calendar recurrence were unavailable at handoff. Check the owner's scheduler before recreating it. This file cannot transfer a scheduled job, authentication, permissions or private chat context. Use one scheduler and one active worker. |

### Start safely

Run from a GitHub-authorized checkout. Inspect outstanding work before switching branches. Never discard uncommitted work.

```bash
git status --short --branch
git fetch origin
git log -5 --oneline origin/main
gh pr list --state open
gh run list --limit 12
gh run list --workflow native-iptv.yml --branch main --limit 10
date -u
```

Inspect the selected run and its publish job with the actual IDs, then verify both release tags and APKs.

```bash
gh run view "$RUN_ID" --json headSha,headBranch,status,conclusion,jobs
gh api "repos/{owner}/{repo}/actions/jobs/$PUBLISH_JOB_ID" --jq '[.head_sha,.conclusion,.completed_at],(.steps[]|[.name,.conclusion])'
for tag in "$ANDROID_TAG" "$TV_TAG"; do
  gh api "repos/{owner}/{repo}/releases/tags/$tag" --jq '.target_commitish, (.assets[]|select(.name|endswith(".apk"))|[.name,.state,.size,.updated_at])'
done
```

- Require successful main publish, signing and upgrade checks, matching source revision and both required uploaded nonempty APKs. A branch build, skipped publish, missing asset or failed upload never qualifies. Resolve tag references to commits when necessary.
- **Next new batch = max(publish job completed_at, last required APK upload time) + 30 minutes UTC.** Use uploaded asset updated_at as a conservative check. For #183 the deadline was 09:35:17 UTC on 31 December 2026. Recompute from live data. The 30 minutes is a release cooldown, not the scheduler interval.
- If early, wait the remainder in the same session where possible. Recheck for a newer release, new instructions and active work at wake. If due, proceed immediately. Repair an interrupted batch or failed build without waiting. Do not create empty builds to keep the loop alive.
- Group compatible changes. Branch from refreshed main or resume the existing branch. Record upstream comparisons and checkpoints in the inventory with code changes. Check the workspace, patch application, resource validation and relevant tests, including `python3 release/test-tv-ui.py`. Respect upstream and license requirements.
- Push a reviewed branch and open a PR. When no equivalent run exists, use `gh workflow run native-iptv.yml --ref "$BRANCH" -f phone_only=false`. Follow both compile jobs, selected tests and database checks. Diagnose failures from redacted logs. Branch publish should skip. Recheck main and PR head before merging within granted authority. Monitor main through publication and upstream sync. Verify signatures and both assets as above.
- Update this checkpoint, history and remaining test evidence. Report only meaningful progress or a concrete blocker, with PR, run and verified downloads. Continue the same session after each cooldown while work remains. Pause the recovery task on actual completion. Leave routine GitHub schedules intact.

### Prompt for another assistant or authorized recovery scheduler

> Continue nakulbhalerao120-sketch/Nuvio-Smart-Picks. Read current main AGENTS.md, HANDOFF.md, HISTORY.md and release/iptv/enhanced-tv-inventory.md first. Check new owner instructions, branches, open PRs, active runs, latest successful signed dual release and existing checkpoints. Resume interrupted work first. Follow the release timing, safeguards, testing and reporting rules in HANDOFF.md. Prioritize the remaining stability checks on Android and native Fire Stick. Compare with official Enhanced source, preserve custom features, keep Glass mobile-only and support modern libmpv and ExoPlayer. Avoid duplicate sessions and builds. Use only authorized access. Never expose secrets. Record evidence and the next step in GitHub so another assistant can resume. Pause recovery when complete.

### Checkpoint template

Date UTC · branch and SHA · upstream files and revisions · PR and run · changes by platform · tests passed/failed/skipped · physical device evidence · signed tags and asset times · next eligible UTC · outstanding risks and next action.
