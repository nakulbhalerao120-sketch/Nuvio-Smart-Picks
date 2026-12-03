"""Install shared Android-native guide into the patched mobile or TV checkout."""
from pathlib import Path
from shutil import copyfile
import sys

root = Path.cwd()
tv = sys.argv[1] == "tv"

def inject(path, anchor, insertion):
    source = path.read_text()
    if source.count(anchor) != 1:
        raise ValueError(f"Expected one insertion point in {path}")
    path.write_text(source.replace(anchor, insertion + anchor))

module = root / ("app/src/main" if tv else "composeApp/src/androidMain")
target = module / ("java" if tv else "kotlin") / "com/nakul/nuvio/guide/ChannelGuide.kt"
target.parent.mkdir(parents=True, exist_ok=True)
copyfile(Path(__file__).with_name("ChannelGuide.kt"), target)
manifest = module / "AndroidManifest.xml"
src = manifest.read_text()
start = src.index(">", src.index("<application")) + 1
manifest.write_text(src[:start] + '\n        <activity android:name="com.nakul.nuvio.guide.ChannelGuide" android:exported="false" />' + src[start:])
if tv:
    settings = next(module.rglob("SettingsScreen.kt"))
    inject(settings, "import androidx.compose.runtime.rememberCoroutineScope", "import kotlinx.coroutines.flow.first\n")
    inject(settings, '        SettingsActionRow(title = "Downloads"', '''        SettingsActionRow(title = "Live TV guide", subtitle = "Channel listings from installed live TV add-ons", onClick = {
            railScope.launch {
                val host = generateSequence(settingsContext as android.content.Context?) {
                    (it as? android.content.ContextWrapper)?.baseContext
                }.filterIsInstance<com.nuvio.tv.MainActivity>().firstOrNull() ?: return@launch
                val urls = host.addonRepository.getInstalledAddons().first().filter {
                    it.enabled && (it.name.contains("cncverse", true) || it.name.contains("pengu", true))
                }.map { it.baseUrl }
                host.startActivity(android.content.Intent(host, com.nakul.nuvio.guide.ChannelGuide::class.java)
                    .putStringArrayListExtra("sources", ArrayList(urls)))
            }
        })
''')
else:
    action = next(module.rglob("DownloadLocation.android.kt"))
    inject(action, '    TextButton(onClick = {\n        val current', '''    TextButton(onClick = {
        val urls = com.nuvio.app.features.addons.AddonRepository.uiState.value.addons.filter {
            val name = it.manifest?.name.orEmpty()
            it.enabled && (name.contains("cncverse", true) || name.contains("pengu", true))
        }.map { it.manifestUrl }
        context.startActivity(Intent(context, com.nakul.nuvio.guide.ChannelGuide::class.java)
            .putStringArrayListExtra("sources", ArrayList(urls)))
    }) { Text("Live TV guide") }
''')
