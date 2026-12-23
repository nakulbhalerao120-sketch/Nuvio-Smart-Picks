from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

checker = Path(__file__).resolve().with_name("check-tv-ui.py")
with TemporaryDirectory() as root:
    src = Path(root, "app/src/main")
    src.mkdir(parents=True)
    for source, dex, label, allowed in [
        ("class Glasses", b"Video", "Picture", True),
        ("DialogBackdropBlur()", b"Video", "", False),
        ("", b"DialogBlurRadiusKt", "", False),
        ("rememberNuvioBackdrop()", b"Video", "", False),
        ("", b"isLiquidRefractionSupported", "", False),
        ("", b"StaticBackdropGlassNode", "", False),
        ("", b"Video", "Solid Glass Bar", False),
        ("class PlayerLiquidGlass", b"Video", "", False),
        ("", b"NavigationBarGlassSettings", "", False),
        ("", b"Video", "Glass UI", False),
        ("", b"Video", "liquid_glass", False),
        ("", b"", "", False),
    ]:
        (src / "Player.kt").write_text(source)
        with ZipFile(Path(root, "test.apk"), "w") as apk:
            if dex:
                apk.writestr("classes.dex", dex)
            apk.writestr("resources.arsc", label.encode("utf-16le"))
        result = run([sys.executable, checker, "test.apk"], cwd=root, capture_output=True)
        if (result.returncode == 0) != allowed:
            raise RuntimeError((source, dex, label, result.stderr))
    for early in (True, False):
        read = "audioOrderSettings.playerSettings.collect {}"
        init = "PlaybackDeviceSupport.init(this)\n        super.onCreate()"
        (src / "NuvioApplication.kt").write_text("super.onCreate()\n" + (read + init if early else init + read))
        with ZipFile(Path(root, "test.apk"), "w") as apk:
            apk.writestr("classes.dex", b"Video")
        result = run([sys.executable, checker, "test.apk"], cwd=root, capture_output=True)
        if (result.returncode == 0) == early:
            raise RuntimeError(("startup order", early, result.stderr))
print("TV guard regression checks passed")
