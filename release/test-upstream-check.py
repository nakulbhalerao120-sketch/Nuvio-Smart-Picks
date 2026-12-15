import importlib.util
import json
import os
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("sync", Path(__file__).with_name("advance-upstreams.py"))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)
now = datetime(2026,12,14,10,tzinfo=timezone.utc)

class UpdateTests(unittest.TestCase):
    @staticmethod
    def asset(name, size=100):
        return json.dumps(dict(targetCommitish="old", assets=[dict(name=name, size=size)]))

    def test_partial_release_recovery(self):
        for tv_only, head, size, event, bump in [
            (False, "old", 100, "schedule", False),
            (False, "new", 100, "schedule", True),
            (True, "new", 100, "schedule", True),
            (True, "old", 0, "workflow_dispatch", True),
            (False, "new", 100, "workflow_run", False),
        ]:
            with self.subTest(tv_only=tv_only, head=head, size=size, event=event), tempfile.TemporaryDirectory() as folder:
                root = Path(folder) / "release/iptv"
                root.mkdir(parents=True)
                phone = root / "official-android.json"
                tv = root / "upstream-cursors.json"
                phone.write_text(json.dumps(dict(version="1.0-beta.9", code=10)))
                tv.write_text(json.dumps(dict(tv=dict(tag="1"), tvCode=22)))
                tag, name = ("tv-v1.tv.22", "Nuvio-v2-TV-armeabi-v7a.apk") if tv_only else ("auto-1.0-beta.9", "Nuvio-v2.apk")
                responses = [json.dumps([dict(tagName=tag)]), self.asset(name, size)]
                cwd = os.getcwd()
                try:
                    os.chdir(folder)
                    with patch.object(sync, "gh", side_effect=responses), patch.object(sync.subprocess, "check_output", return_value=head):
                        decision = sync.decision(event, [], now)
                finally:
                    os.chdir(cwd)
                self.assertEqual(decision, "no build requested" if event == "workflow_run" else "build")
                self.assertEqual(json.loads(phone.read_text()), dict(version="1.0-beta." + str(9 + bump), code=10 + bump))
                self.assertEqual(json.loads(tv.read_text()), dict(tv=dict(tag="1"), tvCode=22 + bump))

    def test_running(self):
        with patch.object(sync, "advance") as check:
            for status in ["queued","in_progress","waiting"]:
                self.assertEqual(sync.decision("schedule",[{"status":status}],now),"build already active")
            check.assert_not_called()

    def test_retry(self):
        run = dict(status="completed", conclusion="failure", updatedAt="2026-12-14T08:00:00Z")
        with patch.object(sync, "advance", return_value=True):
            self.assertEqual(sync.decision("schedule",[run],now),"retry cooldown")
            self.assertEqual(sync.decision("workflow_dispatch",[run],now),"build")
            run["updatedAt"]="2026-12-14T06:00:00Z"
            self.assertEqual(sync.decision("schedule",[run],now),"build")

    def test_missing_asset_never_loops(self):
        with patch.object(sync,"gh",return_value="[]"):
            self.assertEqual(sync.decision("workflow_run",[],now),"no build requested")
            self.assertEqual(sync.decision("schedule",[],now),"build")

    def test_beta_order(self):
        releases = [dict(tag_name="1.1.0-beta."+str(n),draft=n==9,assets=[dict(name="app.apk")] if n!=8 else []) for n in [10,9,8,7]]
        with patch.object(sync,"gh",return_value="\n".join(map(json.dumps,releases))):
            self.assertEqual(sync.newest("repo","1.1.0-beta.6"),"1.1.0-beta.7")
            self.assertEqual(sync.newest("repo","1.1.0-beta.7"),"1.1.0-beta.10")
            self.assertIsNone(sync.newest("repo","1.1.0"))

    def test_enhanced_advances_both_builds(self):
        with tempfile.TemporaryDirectory() as directory:
            self.addCleanup(os.chdir,os.getcwd())
            os.chdir(directory)
            root=Path("release/iptv")
            root.mkdir(parents=True)
            phone=root/"official-android.json"
            tv=root/"upstream-cursors.json"
            phone.write_text(json.dumps(dict(tag="1",version="1.0-beta.9",code=10)))
            tv.write_text(json.dumps(dict(tv=dict(repo="tv",tag="1"),enhanced=dict(repo="enhanced",tag="1"),tvCode=22)))
            responses=['[{"tagName":"auto-1.0-beta.9"},{"tagName":"tv-v1.tv.22"}]',self.asset("Nuvio-v2.apk"),self.asset("Nuvio-v2-TV-armeabi-v7a.apk"),"sha"]
            with patch.object(sync,"gh",side_effect=responses),patch.object(sync,"newest",side_effect=[None,None,"2"]):
                self.assertEqual(sync.decision("workflow_run",[],now),"build")
            self.assertEqual(json.loads(phone.read_text())["code"],11)
            self.assertEqual(json.loads(tv.read_text())["tvCode"],23)
            self.assertEqual(json.loads(tv.read_text())["enhanced"]["tag"],"2")

if __name__ == "__main__":
    unittest.main()
