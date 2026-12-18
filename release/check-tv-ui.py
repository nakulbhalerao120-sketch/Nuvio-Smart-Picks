"""Keep the Enhanced mobile Glass UI out of native Fire TV packages."""
from pathlib import Path
import sys
from zipfile import ZipFile

for path in Path("app/src").rglob("*.kt"):
    text = path.read_text(encoding="utf-8")
    if any(marker in text for marker in ("Glass UI", "GlassUiStyle", "GlassUiSettings", "UserWallpaper.style")):
        sys.exit(f"Mobile Glass UI reference in {path.name}")
    if path.name == "UserWallpaper.kt" and (".blur(" in text or "hazeEffect" in text):
        sys.exit("TV wallpaper must remain free of glass effects")

with ZipFile(sys.argv[1]) as apk:
    dex = [entry for entry in apk.namelist() if entry.endswith(".dex")]
    if not dex:
        sys.exit("No DEX to check")
    for entry in dex:
        if b"Glass UI" in apk.read(entry):
            sys.exit("Mobile Glass UI label found in TV DEX")
print("TV UI exclusion checks passed")
