"""Advance signed mobile and TV builds together. A failed build retains its inputs for retry."""
import json
import re
import subprocess
from pathlib import Path

def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)

def newest(repo, current):
    pages = json.loads(gh("api", "--paginate", "--slurp", f"repos/{repo}/releases?per_page=100"))
    def version(tag):
        match = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)(?:-beta\.(\d+))?", tag)
        if match:
            major, minor, patch, beta = match.groups()
            return (int(major), int(minor), int(patch), beta is None, int(beta or 0))
    candidates = [r["tag_name"] for page in pages for r in page if not r["draft"] and
                  version(r["tag_name"]) and version(r["tag_name"]) > version(current) and
                  any(a["name"].endswith(".apk") for a in r["assets"])]
    return min(candidates, key=version) if candidates else None

def advance():
    root = Path("release/iptv")
    mobile_path = root / "official-android.json"
    upstream_path = root / "upstream-cursors.json"
    mobile = json.loads(mobile_path.read_text())
    state = json.loads(upstream_path.read_text())
    releases = json.loads(gh("release", "list", "--limit", "200", "--json", "tagName"))
    published = {r["tagName"] for r in releases}
    for tag, asset in [(f'auto-{mobile["version"]}', "Nuvio-v2.apk"),
                       (f'tv-v{state["tv"]["tag"]}.tv.{state["tvCode"]}', "Nuvio-v2-TV-armeabi-v7a.apk")]:
        if tag not in published or asset not in json.loads(gh("release", "view", tag, "--json", "assets", "--jq", "[.assets[].name]")):
            return True
    changed = False
    for repo, entry in [("NuvioMedia/NuvioMobile", mobile), (state["tv"]["repo"], state["tv"]), (state["enhanced"]["repo"], state["enhanced"])]:
        tag = newest(repo, entry["tag"])
        if tag:
            entry.update(tag=tag, sha=gh("api", f"repos/{repo}/commits/{tag}", "--jq", ".sha").strip())
            changed = True
    if changed:
        mobile["code"] += 1
        prefix, number = mobile["version"].rsplit(".", 1)
        mobile["version"] = f"{prefix}.{int(number)+1}"
        state["tvCode"] += 1
        for path, data in [(mobile_path, mobile), (upstream_path, state)]:
            path.write_text(json.dumps(data, indent=2) + "\n")
    return changed

if __name__ == "__main__":
    print("build" if advance() else "current")
