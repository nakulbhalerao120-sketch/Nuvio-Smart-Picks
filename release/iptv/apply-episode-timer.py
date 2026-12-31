"""Port Enhanced e4b7904f's end-of-episode mode to native one-click controls."""
from pathlib import Path
import sys
mobile = sys.argv[1] == 'android'
base = Path('composeApp/src/commonMain/kotlin/com/nuvio/app/features/player' if mobile else 'app/src/main/java/com/nuvio/tv/ui/screens/player')
def edit(name, old, new):
    file = base / (name + '.kt')
    text = file.read_text()
    if text.count(old) != 1:
        raise ValueError(f'Expected one anchor in {name}: {old[:70]} (found {text.count(old)})')
    file.write_text(text.replace(old, new))

edit('QuickKeys', 'internal fun nextSleep(minutes: Int)', '''internal fun selectEpisodeEnd(minutes: Int, available: Boolean, armed: Boolean) =
    available && !armed && minutes == 90

internal fun nextSleep(minutes: Int)''')
edit('QuickKeys', 'internal fun quickKeys(', '''internal fun quickKeys(
    episodeAvailable: Boolean, endArmed: Boolean, armEnd: (Boolean) -> Unit,''')
edit('QuickKeys', '''if (sleep == 0) "Off" else "$left min", sleep > 0) {
            sleep = nextSleep(sleep)''','''when {
            endArmed -> "End of episode"
            sleep == 0 -> "Off"
            else -> "$left min"
        }, endArmed || sleep > 0) {
            armEnd(selectEpisodeEnd(sleep, episodeAvailable, endArmed))
            sleep = if (endArmed) 0 else nextSleep(sleep)''')

if mobile:
    edit('PlayerScreenRuntimeState', '    var nextEpisodeAutoPlayAutomatic by', '''    var sleepEpisode by mutableStateOf<Pair<Int?, Int?>?>(null)
    val sleepAtEnd: Boolean get() = sleepEpisode != null && sleepEpisode == (activeSeasonNumber to activeEpisodeNumber)
    var nextEpisodeAutoPlayAutomatic by''')
    edit('PlayerScreenRuntimeUi', '        quickKeys(', '''        LaunchedEffect(activeSeasonNumber, activeEpisodeNumber) {
            if (!sleepAtEnd) sleepEpisode = null
        }
        quickKeys(
            activeSeasonNumber != null && activeEpisodeNumber != null && !isLiveTv,
            sleepAtEnd,
            { enabled ->
                sleepEpisode = if (enabled) activeSeasonNumber to activeEpisodeNumber else null
                if (enabled && nextEpisodeAutoPlayAutomatic) cancelNextEpisodeAutoPlay()
            },''')
    edit('PlayerScreenRuntimeSourceActions','        (!automatic || (','        (!automatic || (!sleepAtEnd &&')
    edit('PlayerScreenRuntimeEffects','val shouldShow = nextEpisodeInfo != null && !nextEpisodeCardDismissed && isAtNextEpisodeThreshold()', 'val shouldShow = !sleepAtEnd && nextEpisodeInfo != null && !nextEpisodeCardDismissed && isAtNextEpisodeThreshold()')
    edit('PlayerScreenRuntimeEffects','        nextEpisodeCardDismissed,\n    ) {\n        val shouldShow = !sleepAtEnd','        nextEpisodeCardDismissed,\n        sleepAtEnd,\n    ) {\n        val shouldShow = !sleepAtEnd')
    guide='../livetv/ui/LiveTvGuideScreen'
    edit(guide,'    var selectedGroupId by rememberSaveable { mutableStateOf<String?>(null) }','''    val savedGuideGroup by LiveTvPreferences.userState.collectAsStateWithLifecycle()
    val guideProfile = com.nuvio.app.features.profiles.ProfileRepository.activeProfileId
    var pickedGroup by rememberSaveable(guideProfile, playlistId) { mutableStateOf<String?>(null) }
    val selectedGroupId = pickedGroup ?: savedGuideGroup.lastGroupId?.takeIf { id ->
        settings.rememberLastGroup && (id == ChannelGroup.ALL || sections.any { it.group.id == id })
    }
    fun pickGuideGroup(id: String) {
        pickedGroup = id
        if (settings.rememberLastGroup) LiveTvPreferences.setLastGroup(id)
    }''')
    for group in ['s.group.id','ChannelGroup.ALL']:
        edit(guide,'selectedGroupId = '+group+'; searching = false','pickGuideGroup('+group+'); searching = false')
else:
    edit('PlayerRuntimeController','    internal var currentVideoId: String? = videoId','''    internal val sleepEpisode = androidx.compose.runtime.mutableStateOf<Pair<Int?, Int?>?>(null)
    internal val sleepAtEnd: Boolean get() = sleepEpisode.value != null && sleepEpisode.value == (currentSeason to currentEpisode)
    internal var currentVideoId: String? = videoId''')
    edit('PlayerScreen','        val shortcuts = quickKeys(','''        LaunchedEffect(uiState.currentSeason, uiState.currentEpisode) {
            if (!viewModel.controller.sleepAtEnd) viewModel.controller.sleepEpisode.value = null
        }
        val shortcuts = quickKeys(
            uiState.currentSeason != null && uiState.currentEpisode != null,
            viewModel.controller.sleepAtEnd,
            { enabled ->
                viewModel.controller.sleepEpisode.value = if (enabled) uiState.currentSeason to uiState.currentEpisode else null
                if (enabled) viewModel.controller.resetPostPlayOverlayState()
            },''')
    edit('PlayerRuntimeControllerStreams','internal fun PlayerRuntimeController.playNextEpisode(userInitiated: Boolean = false) {','''internal fun PlayerRuntimeController.playNextEpisode(userInitiated: Boolean = false) {
    if (sleepAtEnd && !userInitiated) return''')
    edit('PlayerRuntimeControllerMetadata','internal fun PlayerRuntimeController.evaluatePostPlayOverlayVisibility(positionMs: Long, durationMs: Long) {','''internal fun PlayerRuntimeController.evaluatePostPlayOverlayVisibility(positionMs: Long, durationMs: Long) {
    if (sleepAtEnd) return''')
    edit('PlayerRuntimeControllerPlaybackEvents','val autoPlayEligible = streamAutoPlayNextEpisodeEnabledSetting &&','val autoPlayEligible = !sleepAtEnd && streamAutoPlayNextEpisodeEnabledSetting &&')
test = next(Path('composeApp/src/androidHostTest' if mobile else 'app/src/test').rglob('ButtonOrderTest.kt'))
edit(str(test.resolve().with_suffix('')), 'class ButtonOrderTest {','''class ButtonOrderTest {
    @Test fun sleepEndOnlyForEpisodicPlayback() {
        assertTrue(selectEpisodeEnd(90, true, false))
        assertFalse(selectEpisodeEnd(90, false, false))
        assertFalse(selectEpisodeEnd(60, true, false))
        assertFalse(selectEpisodeEnd(0, true, true))
        assertEquals(0, nextSleep(90))
    }''')
