# Enhanced feature port inventory

Source revision `02378b6ff053a23b0d4dd293a4d91a960ca2c9ac` of luqmanfadlli/NuvioMobile-Enhanced. Each entry tracks the native Fire TV port. Device verification is pending unless recorded explicitly.


### Home

- **Hero trailer autoplay** — Fire TV ModernHomeHero uses the focused backdrop trailer preference. Android has opt-in foreground previews when the banner is settled and visible. Rotation resumes after completion or failure. Device testing pending.
- **Trailer start with sound** — Fire TV ModernHomeContent supports the muted preference. Android Home has independent sound and delay controls, muted by default. Device testing pending.
- **Trailer start delay** — Fire TV ModernHomeContent uses the expansion delay. Android Home has independent sound and delay controls, muted by default. Device testing pending.
- **Hero style** — Local Card style hero toggle in Android HomescreenSettingsPage and TV LayoutHomeLayoutSection. Android insets both the hero and its reserved space and disables card parallax. TV frames the carousel backdrop and Modern media and gradient layers, leaving focus targets intact. Default off. Device checks pending.
- **Dynamic background** — Optional Home banner gradient on mobile and both TV hero layouts using the cached framing sample. Off by default. Full page and device checks remain.
- **Catalog accent underline** — Android ShelfComponents uses the profile theme preference. Fire TV Classic and Modern catalog headings use LayoutPreferenceDataStore and the native focus color. Off by default. Device review pending.
- **Smart hero framing** — Android HomeHeroSection uses the existing Enhanced BackdropFocusState. ModernHomeHero and HeroCarousel on TV share the focus algorithm with a 64-entry cache and fall back to normal framing on oversized images. Seven pure Kotlin framing tests passed locally. Full builds and device testing pending.
- **Accent gradient on more surfaces** — Enhanced e4cf7b5 theme gradients applied to Android primary buttons and settings icons alongside existing catalog underlines. Native TV uses gradients on enabled unfocused settings icons and optional Classic and Modern shelf underlines. Keep focus and disabled indicators distinct. Profile Insights and Taste DNA styling depend on their future port. Device contrast checks pending.

### Appearance

- **App background** — Image picker, HTTPS URL and reset on Android browsing surfaces and native TV Home. Hardware and screen coverage checks pending.
- **Glass UI** — Android mobile only. Off by default with Dark, Balanced and Vivid surface opacity over a blurred wallpaper where supported. Fire TV excluded by user request, including future ports. CI checks TV source and APK for mobile Glass UI markers. Check device rendering and additional surfaces.
- **More posters in landscape** — Discover, Library and collection folders target six on phones and seven on tablets, with a narrow-pane guard. TV adjusts default portrait card widths for adaptive grids while retaining custom sizes and wide artwork. Verify focus scaling on hardware.

### Player

- **Tap-to-seek on the timeline** — Android PlayerTimeline uses the same Material Slider change and finish callbacks as Enhanced beta 7. TV PlayerScreen supports remote seeking. Verify taps and remote response on devices.
- **Volume Boost** — Android adapts Enhanced 0fd2c288 combined volume to the native amplification control including libmpv. Start a second right-side swipe at full volume for up to +6 dB (about 200%). Down returns to system range. Manual gains above 6 dB stay under Audio control. TV retains remote Audio amplification. Hardware checks pending.
- **Stream Quality Chooser** — Media3 adaptive video resolution selection in the track overlay on both devices. Auto clears video overrides only. libmpv selects exposed video tracks by ID and supports Auto. Device checks pending.
- **Info Button** — Both players render StreamInfoOverlay. Control placement in each layout and hardware checks pending.
- **Picture in Picture button** — Android modern, foldable and legacy controls respect the top-row visibility setting and call PlayerPictureInPictureManager on capable devices. No manual PiP entry in native TV. Fire TV capability testing pending.
- **Gesture readouts** — Android PlayerScreenRuntimeGestureActions populates seek target, signed delta and volume/brightness level. PlayerGestureOverlay renders both layouts. Fire TV uses remote input. Verify readings on hardware.
- **Swipe to Seek toggle** — Independent mobile touch setting in PlaybackInterfaceSettings, default on with profile storage. Fire TV uses remote seek in PlayerScreen and has no touch surface. Regression test passed and released in Android 204.
- **Hardware keyboard shortcuts** — PlayerScreenRuntimeUi guards panels and saves progress on Escape. PlayerScreen uses alphabetic keyboard input for space, seek and volume when controls are hidden. Released with Android 202 and TV 1122. Verify with Bluetooth hardware and a remote.
- **Adjustable subtitle transparency** — Both settings editors expose background and text opacity. Checked SubtitleAppearanceSettings and SubtitleAppearanceEditor. Device review pending.
- **Subtitle background per line** — Implemented in both StyledSubtitle renderers, default on with an optional single box. Released in builds 199 and 1119. Device verification pending.
- **Subtitle shadow** — Existing settings on both platforms control shadow size and opacity in StyledSubtitle. Device review pending.
- **Outline blur** — Android and Fire TV support levels 0–10 in subtitle settings. Layered strokes approximate a soft outline on older devices. Test sharpness and performance on hardware.
- **Subtitle style per device** — Android and TV SharingRules default player subtitle appearance to local, including ASS styles. Explicit sharing selections override this default. Language and accessibility filters retain their existing policy. LocalSubtitleStyleTest checks both sync directions. Physical device verification pending.
- **Custom subtitle fonts** — Fire TV has SubtitleFontPicker, SubtitleFontUploadServer and SubtitleFonts.kt validation for TTF and OTF. Android host CI passed SubtitleFontImportTest for importing, reloading, duplicate detection and malformed file rejection. Fire TV font validation, line height and low-memory worker policy passed in GitHub Actions run 48915626007. On-device rendering and script fallback still require verification.
- **Hebrew subtitle punctuation fix** — Enhanced e4cf7b5 Android implementation and tests match official Android beta 9. Ported the matching TV 0beceefa punctuation and dialogue fixes onto beta 6. The player source and unit suite match across platforms except for package declarations. Verify styled subtitles on devices.
- **Sync subtitles by ear** — Android Heard and Saw touch controls and native Fire TV delay slider OK and Up shortcuts implemented. Released in builds 199 and 1119. Device verification pending.
- **Buffered range on the legacy seek bar** — Compared Enhanced e4cf7b5 against Android PlayerTimeline and TV PlayerScreen. Android now returns zero for an unknown duration and clamps the buffered fraction. TV already guards duration and draws the buffered range behind played progress in PlayerProgressFill. Editor moves within visible or hidden groups like Enhanced LegacyPlayerButtonsSettingsDialog and restores selection after editing. Hardware checks pending.
- **Seek bar thumbnails** — Mobile PlayerTimeline calls SeekThumbAbove and TV PlayerScreen uses SeekThumbOverBar. Device tests for HLS streams and memory use pending.
- **Player buttons** — Partial. Device-local reorder, hide and reset for main Android actions and native Fire TV secondary controls. Android adds alignment and arrow cutoff. TV Play and More remain fixed. Android header editor keeps lock and back fixed. Edit in playback via pencil on Android or long press More on TV. Editor moves within visible or hidden groups like Enhanced LegacyPlayerButtonsSettingsDialog and restores selection after editing. Hardware checks pending.
- **Keeps playing when audio moves** — iOS-specific behavior. Review whether a native Fire OS equivalent applies.
- **Keeps playing behind Notification Center** — iOS-specific behavior. Review whether a native Fire OS equivalent applies.
- **Movie recommendations** — Enhanced 0fd2c288 timing adapted for Android More Like This and optional native TV post-play timing. Later snoozes for 60 seconds of playback. TV retains percentage default. Hardware and provider checks pending.
- **Night mode** — Both Media3 players have NightModeAudioProcessor and audio settings. Added processor tests to both CI builds. libmpv uses a labelled compressor and limiter for decoded audio. Device filter availability pending.
- **Anime4K** — Partial. Enhanced 0fd2c288 licensed shader assets for libmpv on Android and Fire TV. Device-local off by default. Media3 shader pipeline added before ASS composition on both platforms, bypassed during tunneling. GPU and device checks pending.
- **Plain controls** — Device-local end time toggle in both players. Android standard and legacy controls show a speed-adjusted estimate and can hide the seek buttons and header and time backgrounds. TV buttons already have transparent resting surfaces and D-pad seeking. Device checks pending.
- **Title logo in the player** — Show title logo defaults off on each device. Android uses launch artwork or the existing metadata lookup in standard, timeline and folded controls. Fire TV uses player artwork including TMDB enrichment when enabled. Both retain text on image failure. Device checks pending.
- **Skip Intro timing** — Android and native TV Skip segments settings now store a local offset from -60 to +60 seconds. Intro, OP and mixed OP use the adjusted button time. Early display never triggers early automatic seeking. Check touch and remote on devices.
- **Skip buttons on the right** — PlayerPlaybackOverlays stacks Next Episode above the measured skip control on Android. TV PlayerScreen places Skip at the end unless post-play actions coexist, preserving left/right focus. Device review pending.
- **Watched threshold** — Enhanced beta 7 Android Watch progress dialog and native TV autoplay Select row. Device-local 80, 85, 90 (default), 95 or 99 percent. Provider overrides retained. Device review pending.
- **Download speed while loading** — Android and Fire TV Media3 loading status samples network transfers per source, excluding disk reads. P2P stats retained. libmpv reads cache-speed while loading. Blu-ray and device verification outstanding.
- **Mini player** — Android system PiP is distinct from Enhanced in-app browsing. Floating playback while navigating the catalog remains outstanding. No corresponding Fire TV mini player found.
- **Private viewing** — Enhanced 0fd2c288 playback guards adapted for Android and native TV. Device setting defaults off. Guard internal and external progress writes, tracker and add-on playback events. End-to-end account checks pending. External apps can maintain their own history.

### Live TV

- **M3U playlists** — Native implementation identified in M3uParser.kt on both platforms. End-to-end parity with Enhanced remains unverified.
- **Xtream** — Native implementation identified in XtreamClient.kt on Android and the get_live_streams path in LiveTvRepository.kt on TV. End-to-end parity with Enhanced remains unverified.
- **Stalker Portal** — Native implementation identified in StalkerClient.kt and StalkerGateway.kt on both platforms. End-to-end parity with Enhanced remains unverified.
- **TV guide (EPG)** — Native implementation identified in XmltvParser.kt on both platforms. End-to-end parity with Enhanced remains unverified.
- **Quality chooser** — Same Media3 menu for multiresolution live channels using the player track overlay. Fire TV dedicated Live TV gear and direct audio dialogs also expose this control. Selected item requests focus. Device checks pending.
- **DRM channels** — Partial. Both M3uParser implementations and M3uParserDrmTest cover Kodi playlist properties. Fire TV LiveTvMediaSourceBuilder handles Widevine and ClearKey. Android MultiviewMediaSource handles Widevine and the player has ClearKeyDrmSessionManager. Android routes protected playlist channels to Media3 with explicit license headers and local ClearKey support. This overrides libmpv for protected channels. Remote licenses use separate request headers and the configured license endpoint on both platforms. Verify with licensed fixtures. Device verification pending.
- **Category search** — Released for Android (195) and Fire TV (1115). Both passed CI. Physical device verification is pending.
- **Show Live TV in navigation** — Android LiveTvSettingsPage and MainTabsDestination use showInSidebar. Fire TV SideMenuSettingsContent toggles the same setting. Android currently allows navigation with no configured source. Check first-run setup access before adding the upstream source gate. Device verification pending.

### Profiles

- **Profile Insights** — Partial on both platforms. Watch Stats shows time mix, play mix and leading genre for the selected profile and range. Active profile library breakdown counts distinct titles by type. Enhanced 0fd2c288 genre shares adapted to aggregate genre play counts, top seven plus Other. Multi-genre plays contribute to each genre. Library and Watched overlap uses distinct type and ID pairs on both platforms. A watched episode counts its series once. Active profile now shows distinct in-progress items from playback records using completion rules and filtering live URLs. Remaining collections and device review pending.
- **Custom profile background** — Enhanced e4cf7b5 ProfileEditScreen URL entry adapted to the existing Android profile card and native TV Background tab. Retains membership checks, catalog selection and profile_background_url sync. Input tests cover trimming, query preservation, schemes, length and empty hosts. Remote typing and cross-device rendering need device checks.
- **Biometric unlock** — Android 11+ primary profile selection. Opt in with PIN and strong biometric, device-bound AndroidKeyStore key invalidated by enrollment changes. Revalidate via normal PIN flow. Manual PIN available. Fire TV keeps PIN only. Physical verification pending.

### Details & discovery

- **More Like This → View All** — Grid on both platforms with TMDB paging and duplicate removal. Trakt and SIMKL show supplied entries only. Device checks pending.
- **Episode navigator** — Enhanced e4cf7b5 search and sorting adapted as a season dialog. Android uses Find or sort episodes above multi-episode lists. Fire TV uses long-press on a season tab. Go to lists available numbers and filters the dialog for selection, with Clear, count and Newest aired. The underlying list stays in place. No sticky header. Physical remote and keyboard review outstanding.
- **Progress on episode cards** — Android DetailSeriesContent renders NuvioProgressBar in both layouts. Fire TV EpisodesSection checks isInProgress before drawing progress. Device review pending.
- **Original-language titles** — Partial. Opt-in TMDB title preference in Android and TV details with localized fallback. TMDB details also prefer matching original posters, backdrops and logos independently. Android TMDB recommendations and collections now key their caches by title preference. Fire TV applies the preference to enriched Home cards outside Modern too. Android person credits and entity discovery lists respect the preference with separate caches. Fire TV player enrichment uses the detail preference. Device checks pending.
- **Budget and revenue** — Android and TV convert positive TMDB USD figures to estimated INR crores. Frankfurter USD to INR is cached daily, with an offline estimate. Refresh TMDB enrichment on the next request after 24 hours. Revenue is not verified net. Device review pending.
- **Icon action row** — Enhanced 0fd2c288 stacked actions adapted to existing phone and TV actions with a device-local layout switch. External player and restart remain on existing paths. Remote focus and compact layout checks pending.
- **Download button** — Downloads screen switch defaults on and persists per device. Android pins Download beside Play and keeps it in the menu while Shuffle owns the pinned slot. Fire TV gates movie and episode actions in MetaDetailsScreen. Check remote focus and small-screen layouts on hardware.
- **Trailer start with sound** — Android details uses MetaScreenSettingsRepository for start sound and a 0–10 second cancellable delay. TV uses TrailerSettingsDataStore for background sound and its existing delay. Full-screen TV stays audible. Device testing pending.
- **In-app ratings** — TV MetaDetailsScreen opens RatingDialog for available titleRatingState. Android details controls and provider-specific episode and season rating sync remain to port or verify.
- **Library icon on saved items** — Android DetailActionButtons uses isSaved and TV detail actions use isInLibrary to show Bookmark. Verify after a remote library change.
- **Desktop hero on tablets** — Android MetaDetailsScreen already uses a tablet breakpoint, content width and dedicated action layout. Compare its hero and buttons on a tablet with Enhanced. TV uses a separate native details screen.

### Streams

- **Pinned sources** — The Pin sources menu on phone, tablet and TV prioritizes scraper and add-on labels in the manual list. Local preferences use the profile number. Play Best and resume selection remain independent. Device checks pending.
- **Search bar** — Phone, tablet and Fire TV stream pickers have an inline Search streams control. All terms must match stream metadata. TV filters before pagination and after quality sorting. This uses an inline toggle instead of a persistent Layout setting. D-pad and keyboard checks pending.
- **Smart Sorting toggle** — Android SmartSortMode.ADDON_ORDER restores provider order. Separate Layout switch and TV equivalent still need review.
- **Smart Streams: sort & filters** — Android SmartStreamSettings defines all five modes and SmartStreamControls exposes filters. TV BestFilters applies device and file preferences to selection. TV 1229 adds per-profile Best match, Highest quality, Smallest file, Largest file and Add-on order. Settings restores the prior preference. TV uses the native device and language ranking and keeps pins first.
- **Play best for this device** — Android SmartStreamRanking and TV StreamAutoPlaySelector.playBest with BestFilters are present. Verify the long-press explanation and real-device playback.
- **Device-aware ranking** — TV display resolution tie-breaking passed CI in PR #13. PR #14 passed branch CI for device limits on TV and Android. See run 48934760115. Device testing pending.
- **Preferred audio language** — Android SmartLanguageReader and TV AudioOrder use explicit primary and secondary audio codes followed by the custom Hindi, Marathi and English fallback. TV keeps the order through retries. Device and original language modes still use the custom fallback for ranking.
- **Smart auto-play** — Android StreamsRepository calls SmartStreamRanking.rankForAutoPlay. TV StreamScreenViewModel collects sources and StreamAutoPlaySelector uses PLAY_BEST. Compare timeout and loading UI on devices.

### Library

- **Library Calendar** — Android LibraryScreen already routes to CalendarRepository with library items. TV Library opens Calendar with a Library filter for saved series episodes. Check remote focus and release date coverage on devices.
- **WeTrakr Library** — No dedicated WeTrakr Library implementation found in either native Kotlin tree. Account integration and library UI remain outstanding.
- **AniList Library** — Partial. Watch Stats on both platforms offers public anime lists by username, 20 per page, with progress, status and score. No stored username, private lists, sign-in or write sync. Live service and hardware verification pending.
- **PublicMetaDB Library** — Android and Fire TV Watch Stats open a read-only list browser with paged list items and viewing history. Account testing pending.

### Downloads

- **Wi-Fi-only downloads** — Opt-in Unmetered downloads only in Downloads. Android follows Enhanced network policy through WorkManager and JobScheduler. Changing the rule reschedules active transfers. Fire TV checks at start and during transfer, allows Ethernet and requires retry after interruption. Device tests pending.
- **Custom download location** — Android PlaylistDownloadFolderPicker and AndroidDownloadDocuments handle document folders. Native TV PlaylistDownloadFolderPicker calls chooseFolder and checkFolder. Verify USB storage on hardware.
- **Background downloads (iOS)** — iOS process lifecycle only. Android download persistence needs separate device testing.
- **Legacy download** — iOS-specific behavior. Review whether a native Fire OS equivalent applies.

### Tracking

- **AniList** — SIMKL ID mapping in mobile SimklSyncModels and TV SimklEntryIndex does not provide direct sign-in. Direct account sync remains outstanding.
- **WeTrakr** — No dedicated WeTrakr implementation found in either native Kotlin tree. Account integration and library UI remain outstanding.
- **PublicMetaDB** — Session-only API key entered in the browser dialog. No persistent account, progress sync or writes yet.
- **Sign in with a code** — Android SIMKL now offers a device code below the disconnected provider card alongside browser login. Adapted Enhanced 0fd2c288 device grant with memory-only code, expiry, slow-down and profile guard. Fire TV retains SimklAuthRepository PIN login. Live account verification pending.

### Navigation & settings

- **Floating nav bar on iPad and tablets** — Enhanced 0fd2c288 inline labels and theme font on the Android tablet pill. TV retains its remote sidebar. Verify tablet sizing.
- **Blurred bottom sheets** — Android mobile only. Enhanced BottomSheet uses 24 dp blur. Android requests system blur on supported API 31+ devices. Fire TV keeps the standard dialog background. The TV guard rejects the former blur helper and radius code in source and packaged builds.
- **Nav bar at the top** — Android phone floating styles have a profile position switch in Layout. Tablets already position the bar above content. TV uses a sidebar. Device checks pending.
- **DNS over HTTPS** — ForkDns supports encrypted Live TV lookups on both platforms. App-wide coverage for metadata, playback, tracking and images still needs review.
- **Discord Rich Presence** — No Discord Rich Presence implementation found in either native Kotlin tree. Retired upstream by f9e29bad45. Do not reintroduce personal-token login.

### iOS look and feel

- **Morphed Liquid Glass tab bar** — Requires iPhone and iOS 26 per Enhanced README. Native API unavailable on Android and Fire OS.
- **Skia graphics engine** — Android and Fire TV reuse Coil platform GIF decoders. Enhanced e4cf7b5 HomeCollectionRowSection behavior adapted for Imgur GIFV collection URLs, badges and avatar picker. Android falls back to a cover on load failure. TV keeps the static base under the focus image in classic, grid and modern layouts. TV badge request metadata capped at 96 entries. No iOS Skia rewrite. Device playback and memory profiling remain open.
- **Bundle CJK Font** — Enhanced revision 02378b6 places NotoSans-Regular.ttf in iosApp resources. No matching Android or TV bundled CJK font identified. Check Chinese subtitle glyphs on both players before deciding whether a fallback font is needed. Device verification pending.
- **Subtitles in Picture in Picture** — Enhanced e4cf7b5 PictureInPictureSubtitleComposer is Swift. Android PlayerEngine already scales text using the pre-PiP video height. Native TV has no system PiP entry. Mini player and device subtitle checks remain open.
- **Dolby Vision in Picture in Picture** — Enhanced e4cf7b5 PictureInPictureDolbyVisionConverter is an iOS Swift component. Android uses system PiP on the current player surface. Native TV has no system PiP entry. Profile 5 color fidelity remains unverified on compatible hardware.

### Performance


- **Faster startup** — Enhanced e4cf7b5 StartupPreloader warms saved state during splash. Android predecodes saved profiles and rechecks the stored payload before reuse. Fire TV already loads preferences eagerly on IO and now publishes the selected ID before readiness from one collector. Other Android repository preloads and cold-start measurements remain open.
- **Instant home** — Enhanced 0fd2c288 HomeSnapshot adapted for Android and native TV per-catalog disk cache. Restore up to 20 previews per eligible row for 24 hours while refreshing. Cold start and profile switch device checks pending.
- **Lighter Live TV** — Enhanced e4cf7b5 LiveTvRepository uses lazy channel restoration, parallel source jobs and six-hour guide caching. Android and TV retain disk caches and explicit interval preferences, defaulting to six hours. LiveCacheAgeTest covers expiry and clock skew. TV propagates playlist cancellation. Adjacent stale add-on playlists now fetch in pairs with a shared four-permit catalog gate and ordered persistence. M3U, Xtream and Stalker remain sequential. Both apps now skip speculative channel loading on startup. Live screens, reminders and saved recording schedules can still request channels. Device memory checks remain open.
- **Smoother artwork colours** — Android details reuse cached dominant colors and hero framing samples. TV details share the opt-in tint and Classic Home delays transient empty fades. Verify cold starts and rapid changes on devices.
- **Faster details** — Enhanced e4cf7b5 fetchFirstAvailableMeta starts all providers concurrently. Android detail opens and eligible TV lookups prepare just one fallback after 350 ms, keeping preferred ordering and episode merging. TV skips speculation for catalog sources and duplicate providers. DetailBackupTest covers cancellation, reuse and failure isolation. Device timing pending.
- **Smoother scrolling** — Enhanced e4cf7b5 HomeScreen groups reusable rows by type as both native Home layouts already do. Android CatalogScreen caches duplicate-safe poster keys and observes the pagination threshold. TV CatalogSeeAllScreen indexes first occurrences once per list for remote focus. Grid placeholders use separate content types. Shelf profiling and device frame measurements remain open.
- **Lower memory on iPhone** — iOS-specific. Review Fire OS equivalent if applicable.
- **Lighter subtitle switching** — iOS-specific. Review Fire OS equivalent if applicable.
- **Instant addon switching** — Enhanced e4cf7b5 SmartStreamControls discards results for another filter. Android exposes current source groups during background quality ranking and invalidates stale smart picks on changes to filters, settings or device. TV StreamScreenViewModel already ranks asynchronously. Its Usenet outcome refresh now also respects search, chip and source pins. Hardware latency checks pending.
- **Lighter iOS playback polling** — iOS-specific. Review Fire OS equivalent if applicable.
- **Libass rendering off the main thread** — Android and TV apply LibassWorkerPolicy at startup. It limits native subtitle worker count on low-memory devices. Off-main rendering parity still needs verification.

### Enhanced beta 8 selective port

Run 49243743526 failed applying the entire 02378b6..e4cf7b5 range over official Android beta 8 plus Smart Picks. That range includes overlapping official changes, missing iOS and BadgePattern files and conflicting profile, settings and stream changes. e4cf7b5 is the next diff boundary, not a claim of full parity. Keep comparing against 02378b6 for remaining work.

- Remember brightness is opt-in on Android. Sync the preference, keep the brightness level local. Fire TV cannot set the attached television panel brightness.
- Still review custom fonts, cloud library matching and grids, anime sharpening, AniList, badges and the remaining platform differences. Hardware verification outstanding.

### Official Android beta 9
Applied 8f68717f after the custom patches. The reviewed merge preserves remote input, Live TV calendar and recording handoff, custom watching thresholds, server and on-demand sources, and swipe controls. Beta 9 supplies brightness settings directly. Enhanced remains at e4cf7b5.

### TV beta 7
PR #70 merged. Main run 49888197254 published both signed APKs including TV beta 7 build 1172.

### Enhanced beta 9 compatibility checkpoint
Main run 49951589732 failed replaying the Enhanced merge of d800aa16 over the official Android beta 9 customization. Use 0fd2c288 as a diff boundary only. Ported the bounded Android hero readiness change with success and failure callbacks. This does not establish feature parity. Review e4cf7b5..010a009f6 for filmstrip previews, memory and concurrency controls, loading indicator, splash, font and translations, plus merge fixes through 0fd2c288. Native TV equivalents and device checks outstanding.

### Official TV beta 8
Reproduced the version conflict in run 49967769212. Apply the pinned upstream version hunk separately to preserve FAST_TS_REWIND and apply all other beta 8 files by three-way merge. Future TV deltas start from e5263238. This repair leaves Enhanced feature coverage unchanged.

### Playback and release checks
Android keeps the movie suggestion dismissal and rotation index when seeking outside the final four minutes. Validate with Later, rewind, re-enter the window and advance one minute past dismissal. Both build targets retry transient dependency downloads twice. Enhanced Glass UI remains Android mobile only.
Enhanced Glass UI stays exclusive to Android mobile. Fire TV uses plain text for the profile genre breakdown.
The library comparison uses text only on Fire TV. Enhanced Glass UI code, settings and effects remain excluded from TV builds.
Fire TV exclusion checks now recognize Enhanced LiquidGlass player, settings and navigation names in sources, shader names, DEX and compiled resources. Regression fixtures include UTF-16 labels.
Player editor uses native list selection on TV. Enhanced Glass UI remains Android mobile only.
License isolation does not add Fire TV visual effects. Enhanced Glass UI remains Android mobile only.

### User testing checkpoint
User reported Set 1 working (Home trailer autoplay, sound, delay, card layout and dynamic background). No separate device breakdown. Set 2 awaiting feedback. Enhanced Glass UI remains Android mobile only. Fire TV uses text for the progress count and retains the build exclusion checks.
User reported Sets 2 and 3 working. Set 4 revealed a missing modern Android PiP button. Retest on hardware after publication. Glass UI stays excluded from TV.
Profile Insights adapts Enhanced 0fd2c288 viewing preferences from distinct watched and in-progress titles (62% movie, 38% series threshold), three ongoing entries and twelve saved titles. High activity counts five distinct movies or episodes over seven days across history and progress. Radar watcher uses full ISO dates on saved titles from today onward. Completionist requires ten distinct completed movies or explicit whole-title marks. Episode records now count a series once when the active profile supplies a fully watched marker. No series completion is guessed from unmarked episodes. Fire TV uses text only. Glass UI remains exclusive to Android mobile.
Set 6 reported working. Set 7 issued. TV uses existing profile state without new visual effects. Enhanced Glass UI remains Android mobile only.
Profile Insights now previews up to three recent in-progress titles and the latest episode per series in active-profile Watch Stats. Full collection navigation and device checks remain pending. Enhanced Glass UI remains Android mobile only, excluded from Fire TV.
Active-profile Watch Stats now supports paging through In progress, Library and Watched in groups of five, with previous and collapse controls. Upcoming, Completed and Ongoing collections and device checks remain pending. Enhanced Glass UI stays Android mobile only and excluded from Fire TV.
Completed and Ongoing series now use watched history and profile completion markers. Upcoming and hardware review remain pending. Enhanced Glass UI is Android mobile only, excluded from Fire TV.
Upcoming episodes in active-profile Watch Stats uses the seven-day Enhanced window including today. Android uses CalendarRepository and TV reuses its native calendar without extra polling. Saved IDs only. Device checks and calendar coverage remain pending. Enhanced Glass UI stays exclusive to Android mobile and excluded from Fire TV.
Android and Fire TV libmpv use the existing Night Mode levels and expose only available video tracks. Protected Media3 streams retain the existing path. Enhanced Glass UI remains excluded from Fire TV. Set 9 issued, device results pending.
CNCVerse Jio TV+ uses the EPGShare India XMLTV fallback only with built-in guides and name matching enabled, when native guide metadata is absent. Calendar coverage varies by channel. Glass UI stays exclusive to Android mobile. Sets 10 to 15 issued. Device checks pending.
Set 17 issued. Download policy adds no Glass UI to Fire TV. Enhanced Glass UI remains exclusive to Android mobile.
Fire TV launch recovery skips the Amazon intro animation, avoids waiting on unused add-on data, retries stalled startup and offers a remote-accessible recovery dialog. Classic Home is a temporary fallback for available rows only. Profile and PIN gates remain in place. Hardware confirmation pending.

TV build 1217 removes the separate dialog blur overlay. Enhanced Glass UI remains exclusive to Android mobile. Physical Fire Stick verification remains pending.
Build 1217 also addresses the reported 1216 startup regression. Fire devices skip the shared logo overlay and require a manual profile choice once on ordinary launch. Retry requests the picker again. Pending authentication uses bounded retries without bypassing validation. Check cold launch, PIN, remote selection and subsequent normal launch on hardware.

Android beta.141 adds swipe amplification with host coverage for normal volume, boost, unsupported engines and manual gain. TV keeps remote controls. Enhanced Glass UI remains Android mobile only. Fire Stick 1217 startup confirmation still pending.

Fire TV 1219 addresses an application startup race before MainActivity. Audio preference collection starts after Hilt injection. The TV build guard checks the final patched source. The user reported the preceding logo fix did not resolve startup. Device confirmation pending. Enhanced Glass UI remains Android mobile only.

Android beta.143 adds SIMKL sign-in by code. Test cancel, approval, expiry and profile switch with a consenting account. Fire TV uses its existing remote PIN flow. Enhanced Glass UI remains Android mobile only.

Official Nuvio TV 1.2.0-beta.9 integration resolves nine upstream conflicts. Preserve Live TV calendar and downloads, custom details ordering, poster sizing and split player actions. Adopt deferred focus reads and animated backdrop placement. Enhanced Glass UI remains Android mobile only.

Android beta.145 and TV 1222 adapt Enhanced 0fd2c288 episode navigator controls. Air date ordering has host tests on both targets. Enhanced Glass UI remains Android mobile only.

Android beta.146 adapts Enhanced ProfileBiometricAuth from 0fd2c288. Test cancellation, account switch, enrollment changes, changed PIN and Disable on a supported phone. Enhanced Glass UI remains Android mobile only.

Android beta.147 and TV 1224 align Watch Stats title balance with Enhanced 0fd2c288. Count completed movies, completed series and series with two different episodes played. Include percentages for the active profile. Enhanced Glass UI remains Android mobile only.

Android beta.148 and Fire TV 1225 adapt public AniList browsing with on-demand loading and response fixtures. Enhanced Glass UI remains Android mobile only.

Android beta.149 and Fire TV 1226 adapt Enhanced 0fd2c288 PublicMetaDbApiClient and SyncRepository read paths. Test list and history pagination with an authorized account. Enhanced Glass UI remains Android mobile only.

Android beta.149 and TV 1226 also shipped modern player settings, Night mode shortcuts, TV focus names and exact-match TV resume. Check both engines with real streams and measure Fire Stick time to first frame.

Android beta.150 and TV 1227 adapt Enhanced 293a5a1. Last used reads the existing local account and profile fingerprint for a movie or episode without a network call. Android keeps Best match alongside it. TV preserves party labels and uses its native list. Test source switching, ambiguous matches, changing profiles and reopening a different episode. Enhanced Glass UI stays Android mobile only. No TV Glass settings, code or effects.

Android beta.151 and TV 1228 replace the in-player settings dialog with direct controls for Night mode, Volume boost, Dialogue boost, Sleep timer, Video enhance, Anime4K sharpening, Skip intro and Auto next. Mobile uses the modern action row only. TV uses remote focus labels and horizontal scrolling. Check device audio effects, video effect compatibility, subtitles, timer expiry and remote navigation on both engines. Enhanced Glass UI remains Android mobile only.

Android beta.152 and Fire TV 1229 checkpoint against Enhanced d9b8e52d SmartStreamSettings and SmartStreamRanking. Android already has the five modes. Fire TV adds the Sort action next to Pin sources, ranking the full list before pagination without altering the autoplay choice. Test switching profiles, filtering after sorting and late add-on responses. Enhanced Glass UI stays Android mobile only. Do not port its code, settings or effects to TV.

Android beta.153 and TV 1230 adapt Enhanced 2126f9c5 and selected a8213d6d fixes. The mobile profile switcher can scroll above the PIN pad. Twenty-eight mobile dialogs and sheets and five TV dialogs opt into vertical scrolling. Existing lazy lists own their scrolling. Test short landscape screens, enlarged text, PIN errors, server keyboards and D-pad focus. TV uses its own keyboard and native dimming. Glass UI remains Android mobile only.

Android beta.154 / TV 1231 recovery. Official Android beta 10 (94be015a) changes the subtitle long press and appends translations. Preserve long press on the labeled subtitle action, all official translations and 196 Italian and 207 Vietnamese custom strings. Replayed the official delta and downstream overlays. Verify subtitle toggle, sidecar sync and profile switching on hardware. Enhanced Glass UI stays Android mobile only.

Android beta.155 adapts Enhanced f21b951f pinch zoom on modern Android VOD. Pinch between 80% and 200%, snap near 100%, and reset on Fit, Stretch or Zoom changes. Save one fingerprint and percentage per profile at gesture end. Check engine switches, PiP, subtitle alignment and release identity on a phone. TV 1232 keeps remote resize without touchscreen handling. Glass UI stays Android mobile only.

Android beta.156 and TV 1233 adapt Enhanced 7d65be72. Select the active Saved tab again to switch the library provider using the existing tracking choices. Returning from Cloud or Servers still opens Saved first. Check local and linked provider switches, Back, and profile isolation. AniList and PublicMetaDB browsing in Watch Stats is separate from saved-library sync. Enhanced Glass UI remains Android mobile only.

Android beta.157 and TV 1234 partially adapt Enhanced d9b8e52d. In Library → Cloud, search by title words and year together across the item and a single file. Check "Dune 2021" against Dune.Part.One.2021 and exclude 20210. Clear to restore the provider and type selection. This matches filename years only. Genre, verified release year, movie vs series and watched state still need metadata matching. Download completion cannot stand in for watch history. Enhanced Glass UI stays mobile only.

Android beta.158 and TV 1235 adapt Enhanced d9b8e52d using local Saved metadata. In Cloud search combine #movie or #series with #genre:science-fiction, #year:2021 and #watched or #unwatched. Matches use normalized title prefixes and available years, with profile watch history. Unmatched files remain searchable without tags. No remote enrichment or dropdown parity yet. Run release/test-cloud-tags.py to emit Kotlin checks for both platforms. Enhanced Glass UI stays mobile only.

Android beta.159 and TV 1236 expose Enhanced d9b8e52d Cloud filters as Type, Genre, Year and Watched buttons above search. Select All to remove one filter while retaining text and other filters. Check D-pad focus, Back and combined selections on hardware. Genre and year choices come from Saved titles. Remote enrichment remains outstanding. Enhanced Glass UI stays Android mobile only.

Android beta.160 and TV 1237 adapt Enhanced c026cfde. Library → Cloud → Sort offers provider order, newest, oldest and title in either direction. TorBox timestamps accept ISO, seconds and milliseconds. Premiumize groups use their newest file. Unknown dates stay last in both date orders. Check filtered lists, rotation, folder selection and D-pad navigation. Uses filenames and current screen state. Remote metadata enrichment, WebDAV and persistent profile sort preferences remain open. Enhanced Glass UI stays Android mobile only.

Android beta.161 and TV 1238 recovery for failed sync 50946527148. Enhanced beta 10 a7984704 merged official 9bfdc264 over daca9d0e. Replaying the whole range conflicted in 32 files. Use the release boundary for future diffs, preserving the official Android beta 10 base and prior individual ports. Adapt cf4d97ac to avoid duplicating plain UTF-8 plugin responses and retain original bytes for binary data. Still audit timeout and abandoned search changes 128eff8d and 502ee530 against our runtime, WeTrakr order daca9d0e, sports matching, WebDAV and Cloud enrichment. This checkpoint does not imply complete parity. Enhanced Glass UI remains Android mobile only.

Android beta.162 and TV 1239 adapt Enhanced 502ee530. Skip pending plugin work after a newer stream search takes over and the old search loses its collectors. Android checks after acquiring a scraper permit. TV checks after the stagger delay before joining a shared scraper. Keep active searches and add-ons running. Never reuse skipped results. Test rapid A → B → A switches, simultaneous collectors and profile changes. Both platforms already scope timeouts around scraper execution with permits held through cleanup, unlike the detached task in 128eff8d. No added timeout. Enhanced Glass UI remains Android mobile only.

Android beta.163 and TV 1240 complete profile persistence for Enhanced c026cfde Cloud sorting. Android uses ProfileScopedKey and TV uses the active profile DataStore. Older profiles default to provider order. Test two profiles, relaunch and confirm the separate Saved sort stays unchanged. WeTrakr sorting daca9d0e depends on a provider absent in both trees. Remote enrichment and WeTrakr account integration remain open. Enhanced Glass UI stays Android mobile only.

Android beta.164 and TV 1241 adapt team matching from Enhanced 7233fc1b. If the title lacks an explicit matchup, check team1/team2, two cast strings, then teamA/teamB in poster parameters. Keep existing time checks, edition rules and ordinary all-addon cricket routing. No Jio TV preference or additional network calls. Source pickers and per-addon detail chips remain open. Enhanced Glass UI remains Android mobile only.

Android beta.165 and TV 1242 adapt Enhanced 7233fc1b sports catalog selection. Open Channel Order → Sports sources on mobile or Sports settings → Channels → Sports sources on TV. Device-local choices apply on new live event and overtime lookups. Keep all eligible sources enabled by default. No provider preference, replay filtering or change to playlist playback. Identical display name, type and catalog ID combinations share a toggle. Test relaunch and source selection on hardware. Per-addon detail chips remain open. Enhanced Glass UI stays mobile only.

Android beta.166 and TV 1243 adapt Enhanced 7233fc1b per-addon access to existing sports event pages. For live and upcoming games with add-on results, mobile shows provider buttons and TV offers Sources next to Watch now. Open a provider to choose a stream. Uses results already matched by Smart Picks rather than an additional details fetch. Verify remote Back, two providers, a game without links and playback on hardware. Watch now, cricket routing and replays remain separate. Enhanced Glass UI stays Android mobile only.

Android beta.167 and TV 1244 adapt CloudLibraryPosterGrid from Enhanced 7cef7266. Library → Cloud → Posters switches to a grid and List switches back. Match titles to Saved artwork using release years and episode markers. Default to filenames for missing or ambiguous art. Keep selection, provider filters and playback. Test remote focus and multi-file folders on both devices. Remote metadata enrichment remains outstanding. Enhanced Glass UI remains Android mobile only.

Android beta.168 and TV 1245 audit Enhanced 54630d1a. Removing an automatic series completion badge after a new episode now skips tracker and media server unwatch calls on mobile. Keep explicit unwatch and source-aware Nuvio sync behavior. Tested the real deletion function against mock tracker, server and local sync targets. Native TV SeriesWatchedBadgeSync already updates local badge IDs through WatchedSeriesStateHolder, so no TV tracking change was needed. Check real tracker history after a new episode airs. Enhanced Glass UI stays mobile only.

Android beta.169 and TV 1246 adapt Enhanced 54630d1a CloudLibraryViewSettings. Persist Posters or List alongside library preferences and isolate TV writes by active profile. Keep the existing List default and local artwork fallback. Check layout after restart, changing sort, and switching profiles. Enhanced Glass UI remains Android mobile only and excluded from Fire TV code, effects and settings.

Android beta.170 and TV 1247 adapt Enhanced CloudTitleParser from 54630d1a for Cloud Posters. Show titles, year and episode markers, match local Saved artwork by title and year, and retain original names in List and playback. Check tagged files and ambiguous remakes. No external lookups added. Enhanced Glass UI stays exclusive to Android mobile.

Android beta.171 and TV 1248 adapt Enhanced 54630d1a CloudTitleParser caching. Parse once for both label and artwork. Keep up to 256 results per grid in memory and reuse regular expressions. Tested cache hits, eviction, isolated indexes and title samples. Check scrolling on hardware. Enhanced Glass UI remains exclusive to Android mobile and excluded from Fire TV settings, code and effects.

Android beta.172 and TV 1249 use Enhanced 54630d1a title parsing for Cloud Saved metadata filters. Match full normalized titles and reject ambiguous remakes. Tested tagged names, episode paths, Hindi titles and false prefix matches. Verify genre filters on device. Enhanced Glass UI remains exclusive to Android mobile and excluded from Fire TV settings, code and effects.

Android beta.173 and TV 1250 audit Enhanced 54630d1a StreamBadgePresentation. Android already caches repeated matches. Native TV now remembers up to 128 match results by candidate list and compiled rules, skips large entries and avoids concurrent writes to the badge pool. Tested hits, misses, eviction and rules changes. Check reopening Sources with custom badges on Fire Stick. Enhanced Glass UI remains excluded from TV code, settings and effects.

Android beta.174 and TV 1251 adapt Enhanced 54630d1a PlayerNightMode compressor, gain levels and limiter to both libmpv players. Keep channel layout instead of forcing stereo. Existing Media3 processing and Off are unchanged. Verified synthetic quiet and loud transitions with host FFmpeg for mono, stereo and 5.1 at each level. Device playback still needs listening checks. Enhanced Glass UI remains Android mobile only, excluded from TV code, settings and effects.

Android beta.175 and TV 1252 check Enhanced 54630d1a AnimeShaders against libmpv startup and one-click controls. Clear stale shaders on source changes, skip duplicate application after loading and retry rejected writes. Kotlin fake player checks covered disabled startup, active sharpening, switching off, non-anime content and failed writes. Verify driver behavior on hardware. Enhanced Glass UI remains Android mobile only, excluded from TV code, settings and effects.

Android beta.176 and TV 1253 check Media3 Dialogue boost activation and reject unavailable equalizers through the existing fallback. libmpv retains its independent speech filter. Verify audio output changes on hardware. Enhanced Glass UI stays mobile only. TV build checks now reject additional Enhanced 54630d1a backdrop and refraction classes, paths and shader resources. Added four regression cases.

Android beta.177 and TV 1254 adapt Enhanced 54630d1a Profile Insights watched movies and episode counts as separate active-profile Watch Stats pages. Deduplicate episodes by series, season and episode, newest first. Tests cover duplicate history, completion markers, movies with matching IDs and live exclusions. Check pagination on hardware. Glass UI stays exclusive to mobile, excluded from TV settings, effects and code.

Android beta.178 and TV 1255 expand the Enhanced Profile Insights upcoming collection in Watch Stats. Saved releases lists dated titles from today onward, separate from the seven-day episode guide. Uses local metadata only. Checked date ordering, leap years and duplicated series IDs. Verify page navigation on devices. Glass UI remains Android mobile only and excluded from Fire TV code, settings and effects.

Android beta.179 and TV 1256 adapt Enhanced 54630d1a AniList tracking library status groups to public browsing. Change status or sorting and press Load. Server filters precede pagination. Tested all 28 query combinations and checked sort values against AniList documentation. Live API check blocked by Cloudflare. Signed-in sync remains pending. Glass UI stays Android mobile only, excluded from TV code, settings and effects.

Android beta.180 and TV 1257 adapt AniListApiClient fields from Enhanced 54630d1a. Show year, format, rewatch count, score out of 100 and next airing episode when known in public lists. Kotlin response fixtures passed for both targets. Device and live endpoint verification pending. Glass UI remains Android mobile only, excluded from TV code, settings and effects.

Android beta.181 and TV 1258 check custom modern player buttons alongside Enhanced 54630d1a. Sleep timer now displays remaining minutes and restores the original elapsed-time deadline after activity recreation. Shared libmpv and ExoPlayer controls keep the original preset cycle. Kotlin tests cover rounding, cancellation, expiry and invalid restored times. Check rotation and TV focus on hardware. Glass UI stays exclusive to mobile and excluded from Fire TV code, settings and effects.

Android beta.182 and TV 1259 adapt Enhanced 54630d1a LiveTvEpg quality tokens to native channel name matching. Ignore standalone 2160p, 1080i, 576p, 480p, HQ and LQ without losing feed numbers and language labels. Tested quality variants and names containing HQ. Provider schedule coverage and actual guide refresh still need device checks. Enhanced Glass UI is excluded from Fire TV code, settings and effects.

Android beta.183 and TV 1260 adapt Enhanced 54630d1a LiveTvEpg colon-separated time offsets. Preserve half-hour and quarter-hour minutes in XMLTV feeds, including India. Verified both native parsers against java.time for 105 offsets in both formats and added date rollover tests. Existing cached schedules need a guide refresh. Enhanced Glass UI remains mobile only, excluded from Fire TV settings, code and effects.

Android beta.184 and TV 1261 adapt Enhanced 54630d1a missing XMLTV end times. Infer the next distinct start in each sorted channel batch, otherwise use one hour. Limit missing-end lookback to six hours and preserve valid explicit ends. Tested Android XML parsing with a sample feed and added both platform ordering checks. Check actual listings after refresh. Glass UI is Android mobile only and excluded from TV code, settings and effects.

Android beta.185 and Fire TV 1262 — episode search, Go to and Sort under seasons filter the native cards. More Like This uses a header action. Keep Glass UI exclusive to Android, with native focus on TV. Resolve TV beta.10 trailer, decoder, version and translation conflicts. Verify focus, long labels, season changes and empty results on devices.

Details follow-up — Android adapts Enhanced a7984704 DetailEpisodeRatingMap to existing IMDb and fallback metadata with watched-only visibility. TV retains its native ratings grid and adds visible season summaries. Profile history cards and Taste DNA use active profile data and genre play counts. Download mode prompts before queueing and retains manual selection. Existing mobile trailer filters, custom avatars, primary addon controls, INR and calendar actions retained. Local replay and XML checks passed. Device checks pending.

Android beta.186 / TV 1263 — Enhanced a7984704 profile card, Profile Insights hero, metric pills, watch time and Taste DNA rendering with local active-profile repositories. The app retains tracking and history controls separately. Mobile More Like This uses native PosterGridRow and NuvioBackButton. Carry TMDB episode vote averages, supplement missing series scores and allow unrated cells. Native Fire TV uses GridContentCard and separate profile controls and report panes. No Enhanced Glass on Fire TV. Official mobile fac7ce0a conflicts resolved, including seek tracking in private mode. Enhanced fd846a84 is a review baseline, not a claim of full feature parity. Physical device verification pending.

Android beta.187 / TV 1264 — Library and Downloads recording comparison. Ported LibraryScreen.kt source switch, chip, Torbox action and TrackingAdaptivePicker.kt from luqmanfadlli/NuvioMobile-Enhanced a69544a06b9faf283939e5abbb1e4a5395b98d82. Adapted DownloadsScreen.kt toolbar and LibraryDownloadedContent.kt grouping to profile-visible playable files, existing movie playback and series navigation. Preserved custom transfer preferences behind the gear, cloud facets, servers, Live TV and Sports. Connect opens Tracking for supported providers only (local, Trakt, Simkl, MDBList). Extra Enhanced library backends and active download poster overlays are not ported here. Test phone status bar clearance, source connections, offline playback, cloud search, folder access and Back on hardware. No native Fire TV UI change. Glass remains mobile-only.

Android beta.188 / TV 1265 — Enhanced a69544a06b9faf283939e5abbb1e4a5395b98d82 ProfileInsightsSettingsPage.kt activity keys, runtime split, engagement and genre calculation, translucent Taste DNA accents. DownloadsSettingsPage.kt and SettingsComponents.kt patterns for folder actions and custom settings. Removed Account duplicate. Profile activity uses a dedicated page with Smart Picks history tools. Test empty profiles, duplicate records, completed films, two distinct episodes, private profiles, folder selection and reset. Native TV unchanged, no Glass.

### Android 346 / TV 1266 — details and downloads
Official Android beta 12 conflict resolution preserves Stalker playback, night filters and Trakt PKCE. Android Downloads gear uses Enhanced grouped switches. TV removes the switches from Downloads, targets the hero episode, routes Up to View all, defers keyboard activation, aligns detail rows, and requests TMDB season scores only for missing entries. Both players drop the Anime4K shortcut. Glass remains mobile-only, excluded from Fire TV and Fire Stick including future imports. Device checks pending for Fire OS folder grants, D-pad, ratings and downloads.

### Android 190 / TV 1267 — remote navigation and playback
Compared Enhanced 266a9aa114a5 PlayerControls, MetaDetailsScreen, SearchScreen and DownloadsScreen. Keep Glass mobile only. TV series now puts networks, production where present, cast and trailers before seasons. TV main, episode and shared live search fields require activation. Recheck Fire OS media and all-files grants separately. Both modern rows prioritize captions/audio/aspect and cap contextual shortcuts at 15 total, without Party or Skip Intro buttons. Hardware checks pending for remote focus, folder persistence, and SDR picture changes on mpv and Media3.

### Android 191 / TV 1268 — Fire TV decoder and picture presets
Reviewed Enhanced 266a9aa114a5 PlayerEngine.android.kt and PlayerControls. Retain the modern Tune control, labels and focus. Glass remains mobile only. Fire AFT devices prefer MediaCodec copy-back on upgrade except explicit software mode, with manual override. See mpv-player/mpv#19008 and mpv-android/mpv-android#1088 for device-specific tradeoffs. Verify green band and frame pacing on real AFT hardware. Classic preserves previous mpv tuning per platform. Five custom SDR presets cycle on both players. Test Off, persistence, subtitles and transitions offline with local video.

### Fire TV playback recovery candidate
Reviewed Enhanced PlayerEngine.android.kt at 266a9aa114a5. Install an SDR matrix before ExoPlayer preparation, preserve subtitle effects and skip HDR adjustment. Keep Enhanced Glass mobile-only. Guard terminal resume seeks and try the existing engine switch once after 25 seconds of foreground buffering before the first frame. Verify delayed, disconnected, resumed and completed VOD links, SDR changes while playing, HDR passthrough and subtitles on Fire hardware before calling this resolved.

### TV 1271 / Android 194
Reviewed Enhanced PlayerEngine.android.kt at 266a9aa114a5. Use native mpv keepaspect for Stretch. TV persists a separate libmpv aspect, mobile defaults to Fill for profiles without a saved choice. Reuse the current Video Enhance action and read a volatile preset on the Media3 render thread for BT.709 and BT.2020. Tunneling still bypasses processing. Verify local and streamed videos, toggling Fit and Stretch, HDR highlights and subtitle placement on hardware. Glass stays mobile only.

### Android 195 / Fire TV 1272 — launch credit
Reviewed Enhanced c5dd4da9957d MainActivity and LaunchAnimation. Retain Android 220 dp animated logo and selected app icon. Fade the Made by Nakul credit under the mark and release the Android intro after 2.4 s independently of asset readiness. Fire uses the selected local splash drawable and existing typography. No GPU splash player, network load, focus request or startup gate on Fire. Dismiss on key press, pause, new intents, after 2.4 s or at the 3 s activity timeout. Keep Glass mobile only. Device checks pending for cold launches with and without profiles, offline startup, reduced motion and direct playback.

### Android 196 / Fire TV 1273 — extended launch credit
Reviewed Enhanced c5dd4da9957d LaunchAnimation. Retain original Android logo animation and Fire local icon. Reveal the credit with expanding accent rules, rising title and one light sweep masked to the lettering. Name settles at 1.65 s and holds until 4.42 s. Finish at 5.2 s, with a separate 6 s Fire timeout and remote dismissal. Preserve deep-link routing and startup recovery. Glass stays mobile only. Hardware checks pending for offline launches, reduced motion and profile selection.

### Roadmap 1 — upstream recovery, Android 197 / TV 1274
Reproduced failed run 52436689765. Apply TV 29184842 then 9d4714d8 in order. Resolve five remaining conflicts in Gradle, sidebar navigation and hero layers. Keep FAST_TS_REWIND, pinned routes, fullscreen hiding, focal alignment, tint, trailer drawing and click-to-edit search. Verify later patches against the complete tree. Unexpected deltas fail closed with revision and file diagnostics.

Compared Enhanced fd846a84..266a9aa1 with the existing official mobile a0c3c417 merge. The shared official changes are already applied. Ported Enhanced 8a6bc0ed0 InAppLogger link masking and tests into the actual Android stream and native TV log helpers. Keep the signed updater and omit iOS download handling and store version changes. Advance future deltas from Enhanced beta 12. Mobile Enhanced Glass remains excluded from TV. Local patch replay, XML, TV guard and upstream decision tests passed. Hardware checks and later roadmap batches remain pending.

### Mobile beta 13
Replayed official NuvioMobile 3ec3d60b after beta 12 and custom patches. Preserved calendar, download actions and AutoSync while adding upstream subtitle recovery, audio selection fixes, translations and detail icons. No mobile Glass code goes to TV. Device checks pending.

### Continue Watching performance
Both apps limit cloud lookup to 900 ms with a local fallback and four seconds otherwise, including queue time. Skip unused source fingerprints. Fire TV omits description and path matching during exact selection. On Amazon AFT hardware disable native sidebar blur and hide its selector. Enhanced Glass remains mobile only. Compare slow network, offline and profile switching on hardware.

### Player recovery, remote input and automated checks
Keep MPV watchdog active after ExoPlayer failover without allowing a return loop. Count small cache increments cumulatively and bound repeated surface loss on both clients. Adapt the official mobile watchdog tests for native TV. Main and episode search require matching remote press and release. Expand CI for Exo audio selection, subtitles, stalls, episode focus and source fallback. Hardware checks pending for picture output, slow networks, focus, cold launch and installed upgrades. No mobile Glass port.

### Enhanced beta 13 selective integration — Android 201 / TV 1278

Recovery for 52645372996. The raw 266a9aa1 → e4b7904f6208b815dbe183c8e11ca1d543bee23e merge overlaps official mobile 13 and a different Live TV implementation. Use the pinned revision as the next diff base. This does not indicate complete feature parity. Reuse luqmanfadlli/NuvioMobile-Enhanced d755c015 and its tests for live and event exclusions in WatchProgressRules and WatchProgressRepository. Retain native livetv, offline and adult-content guards. No TV UI changes or Enhanced Glass imports. Pending separate comparison of sports caching, replay search, channel groups, Discord, toolbar and sleep controls with existing implementations. Device checks pending.

### Timer and renderer checks — Android 202 / TV 1279

Adapted PlayerSleepTimerMinuteOptions from Enhanced e4b7904f, PlayerSleepTimer.kt, for both existing single-click controls. Cycle 15/30/45/60/90/off with monotonic deadlines. No new toolbar slots. End-of-episode actions still need separate review. Mirror SDR and HDR renderer matrix checks on Android. Test Fire decoder upgrade selection and explicit overrides. No hardware or picture quality claim.

### Sports replay reliability — Android 203 / TV 1280
Adapted luqmanfadlli/NuvioMobile-Enhanced e4b7904f LiveTvSportsVideoRepository and LiveTvSportsCache for the existing Smart Picks highlights feed. Cache up to 30 nonempty per-event matches for 10 minutes. Retry empty results. Preserve the current listing for up to 12 hours during network failures and search monthly archives independently. Check overlapping days across both sources. Keep native provider and cricket filters. This is in-memory only. Persistent scores, add-on catalogs and direct replay search remain separate. No Glass changes.

### Enhanced 1.1.0 selective integration — Android 204 / TV 1281
Recovery for 52767945891. Enhanced 1b8dea1b64499461065802e9b5dade382853a578 expects SportsHub and toolbar sources absent from the native fork. Use that revision as the next delta base. Port LiveTvSportsMatching.kt multi-day live cricket window to SportsAddonSource on Android and TV. Retain native team, cricket, wrestling and replay filters. No legacy or Glass additions. Pending separate sports player panel, alternate channel and stream lists, fallback and highlight controls. On-device verification pending.

### Add-on catalog persistence — Android 205 / TV 1282
Reviewed Enhanced 26f7d2b8 and LiveTvSportsCache at e4b7904f. Both native SportsRepository implementations already save scores and restore them before refresh. Adapt the add-on cache to native catalog models and preserve team metadata. Use original freshness windows and a 3-hour maximum age on fetch failure. Cap private app cache at 32 slots of 256 KiB per device, keyed by profile, provider, type and catalog. Exclude searches, pagination and playback URLs. Tests cover empty, restored, expired and isolated entries. No UI or Glass changes. Physical offline testing pending.

### Finished-game replay search — Android 206 / TV 1283
Adapted Enhanced e4b7904f LiveTvSportsVideos.kt and LiveTvSportsVideoRepository.kt search, badge and date matching. Preserve native in-app video policy and existing highlights, archive and sports add-on paths. When the curated YouTube list has no match for a finished game, submit team names or event title and “highlights” to YouTube, trying this week then unrestricted dates for recent games. Match native team names and exclude unrelated titles. Reuse native cards, playback and bounded cache. Tests use fixture data. Actual availability depends on YouTube results and regional playback restrictions.

### Episode timer and guide history — Android 207 / TV 1284
Enhanced PlayerSleepTimer.kt e4b7904f and channel groups 72e951ac. Add End of episode after 90 min on modern episodic controls. Cancel pending automatic transitions, keep manual selection and saved autoplay preference intact. Native TV already restores last group and exposes Recently Watched and Favorites. Mobile has both groups and now connects guide selection to the existing per-profile last group preference. Ignore unavailable groups. Enhanced removed Discord Rich Presence in f9e29bad45 because login relied on personal tokens. No legacy or Glass changes. Device checks pending.

### Sports player verification — Android 208 / TV 1285
Reviewed Enhanced PlayerSportsFallback.kt (e4b7904f) against native playback. Mobile already exposes Match Center (scoreboard) and Backups (swap) for live games. TV has the Game panel and alternate channels via Right twice. Keep existing replay search, add-on links, parental checks and backup preferences. Mobile now checks same-game feeds before generic station copies and rejects duplicate direct URLs with the same headers and DRM. Preserve freshly resolved portal requests. TV already checks direct URLs in tryChannelBackup. Run sports watch policy tests on both plus mobile alias and TV playback/launch tests. Keep existing modern toolbar order tests and mobile-only Glass restriction. No legacy changes. Still requires real-device verification of remote focus, cold start, playback and rendering.
