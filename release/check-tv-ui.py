"""Reject Enhanced mobile Glass UI in Fire TV sources and packaged code/resources."""
from pathlib import Path
import re
import sys
from zipfile import ZipFile

markers = ("glassui", "liquidglass", "navigationbarglass", "nuvioglass", "userwallpaper.style", "dialogbackdropblur", "dialogblurradius",
           "nuviobackdrop", "liquidrefraction", "staticbackdropglass", "solidglassbar")
patterns = [
    re.compile(b"|".join(separator.join(re.escape(char.encode(codec)) for char in marker)
                         for marker in markers), re.I)
    for codec, separator in (("ascii", rb"[ _-]*"), ("utf-16le", rb"(?:[ _-]\x00)*"))
]


def check(data, name):
    if any(pattern.search(data) for pattern in patterns):
        sys.exit(f"Mobile Glass UI reference in {name}")


for path in Path("app/src").rglob("*"):
    if not path.is_file():
        continue
    check(path.relative_to("app/src").as_posix().encode(), path.name)
    if path.suffix in {".kt", ".java", ".xml", ".agsl", ".glsl", ".frag", ".vert", ".sksl"}:
        data = path.read_bytes()
        check(data, path.name)
        if path.name == "NuvioApplication.kt" and b"audioOrderSettings.playerSettings" in data:
            # Ignore the separate VPN process and comments about super.onCreate.
            init = data.find(b"PlaybackDeviceSupport.init(this)")
            injected = data.find(b"\n        super.onCreate()", init)
            if init < 0 or injected < 0 or data.index(b"audioOrderSettings.playerSettings") < injected:
                sys.exit("Audio preferences must be collected after Hilt injection")
        if path.name == "UserWallpaper.kt" and re.search(rb"\.blur\s*\(|hazeEffect", data):
            sys.exit("TV wallpaper must remain free of glass effects")

with ZipFile(sys.argv[1]) as apk:
    if not any(name.endswith(".dex") for name in apk.namelist()):
        sys.exit("No DEX to check")
    for name in apk.namelist():
        check(name.encode(), name)
        if name.endswith((".dex", ".arsc", ".xml", ".agsl", ".glsl", ".frag", ".vert", ".sksl")):
            check(apk.read(name), name)
print("TV UI exclusion checks passed")
