"""Refresh public channel metadata using the creator's event matching format."""
import concurrent.futures
import datetime as dt
import json
from pathlib import Path

import channels

path = Path("sports/highlights.json")
old = json.loads(path.read_text()) if path.exists() else {}
now = dt.datetime.now(dt.timezone.utc)
cut = (now - dt.timedelta(days=30)).timestamp()
rows = {r["v"]: r for r in old.get("yt", []) if r["at"] >= cut}


def read(source):
    name, channel, sport, mode = source
    videos = channels._read(channel)
    return [
        dict(v=vid, t=title, at=at, s=sport, c=name,
             d=int(mode == "day" and bool(channels.DAY.search(title))))
        for vid, title, at in videos if at >= cut and channels._title_ok(title, mode)
    ]


success = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    jobs = {pool.submit(read, source): source[0] for source in channels.CHANNELS}
    for job in concurrent.futures.as_completed(jobs):
        try:
            rows.update((r["v"], r) for r in job.result())
            success += 1
        except Exception as err:
            print(jobs[job], type(err).__name__)
if not success or not rows:
    raise SystemExit("No usable public feed update")
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps({"yt": sorted(rows.values(), key=lambda r: -r["at"])}, ensure_ascii=False))
