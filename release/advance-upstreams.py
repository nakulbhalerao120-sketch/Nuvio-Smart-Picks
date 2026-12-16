"""Advance signed mobile and TV builds together. A failed build retains its inputs for retry."""
import json
import os
import sys
from datetime import datetime, timezone
import re
import subprocess
from pathlib import Path

def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)

def newest(repo, current):
    lines = gh("api", "--paginate", f"repos/{repo}/releases?per_page=100", "--jq", ".[] | @json")
    releases = [json.loads(line) for line in lines.splitlines() if line.strip()]
    def version(tag):
        match = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)(?:-beta\.(\d+))?", tag)
        if match:
            major, minor, patch, beta = match.groups()
            return (int(major), int(minor), int(patch), beta is None, int(beta or 0))
    candidates = [r["tag_name"] for r in releases if not r["draft"] and
                  (repo, r["tag_name"]) != ("NuvioMedia/NuvioTV", "1.2.0-beta.7") and
                  version(r["tag_name"]) and version(r["tag_name"]) > version(current) and
                  any(a["name"].endswith(".apk") for a in r["assets"])]
    return min(candidates, key=version) if candidates else None

def advance(retry_missing=True):
    root = Path("release/iptv")
    mobile_path = root / "official-android.json"
    upstream_path = root / "upstream-cursors.json"
    mobile = json.loads(mobile_path.read_text())
    state = json.loads(upstream_path.read_text())
    releases = json.loads(gh("release", "list", "--limit", "200", "--json", "tagName"))
    published = {r["tagName"] for r in releases}
    # A retry runs against current main. Published tags are immutable, so an
    # older half-release cannot be reused after main moves.
    existing = []
    missing = False
    for tag, asset in [(f'auto-{mobile["version"]}', "Nuvio-v2.apk"),
                       (f'tv-v{state["tv"]["tag"]}.tv.{state["tvCode"]}', "Nuvio-v2-TV-armeabi-v7a.apk")]:
        if tag not in published:
            missing = True
            continue
        release = json.loads(gh("release", "view", tag, "--json", "targetCommitish,assets"))
        complete = any(a["name"] == asset and a.get("size", 0) > 0 for a in release["assets"])
        existing.append((release["targetCommitish"], complete))
        missing |= not complete
    if missing:
        if not retry_missing:
            return False
        if not existing:
            return True
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        if all(commit == head and complete for commit, complete in existing):
            return True
        # Allocate a fresh pair without skipping the pending upstream inputs.
        changed = True
    else:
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

def decision(event, runs, now):
    if any(run["status"] != "completed" for run in runs):
        return "build already active"
    # A successful build can prompt another upstream check, but must never
    # dispatch itself again merely because an asset is missing.
    if event == "schedule" and runs and runs[0]["conclusion"] == "failure":
        finished = datetime.fromisoformat(runs[0]["updatedAt"].replace("Z", "+00:00"))
        if (now - finished).total_seconds() < 4 * 3600:
            return "retry cooldown"
    return "build" if advance(retry_missing=event != "workflow_run") else "no build requested"

if __name__ == "__main__":
    if "--check-runs" in sys.argv:
        recent = json.loads(gh("run", "list", "--workflow", "native-iptv.yml", "--branch", "main",
                               "--limit", "30", "--json", "status,conclusion,updatedAt"))
        print(decision(os.environ.get("GITHUB_EVENT_NAME"), recent, datetime.now(timezone.utc)))
    else:
        print("build" if advance() else "current")
