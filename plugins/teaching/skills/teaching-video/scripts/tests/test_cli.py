import json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLI = ROOT / "scripts/video.py"

class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.theme = self.d / "theme"
        self.theme.mkdir()
        shutil.copy(ROOT / "theme/theme.json", self.theme / "theme.json")
        self.env = {**os.environ, "TEACHING_VIDEO_THEME": str(self.theme), "TEACHING_VIDEO_CACHE": str(self.d / "cache")}
    def tearDown(self):
        self.tmp.cleanup()
    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(CLI), *map(str, args)], capture_output=True, text=True, env=self.env)

    def test_new_then_refuses_overwrite(self):
        d = self.d / "lesson-x"
        self.assertEqual(self.run_cli("new", d, "--type", "explain").returncode, 0)
        self.assertTrue((d / "video.json").exists() and (d / "raw").is_dir())
        self.assertNotEqual(self.run_cli("new", d, "--type", "explain").returncode, 0)
    def test_templates_are_valid(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from spec import load
        for kind in ("walkthrough", "explain"):
            self.run_cli("new", self.d / kind, "--type", kind)
            load(self.d / kind / "video.json")
    def test_render_without_setup_says_so(self):
        d = self.d / "lesson-x"
        self.run_cli("new", d, "--type", "walkthrough")
        r = self.run_cli("render", d)
        self.assertEqual(r.returncode, 1)
        self.assertIn("setup", r.stderr)
    def test_promote_without_draft_fails(self):
        self.assertNotEqual(self.run_cli("promote", "--root", self.d).returncode, 0)
    def test_promote_bumps_and_lists_old(self):
        d = self.d / "lesson-x"
        self.run_cli("new", d, "--type", "walkthrough")
        v = json.loads((d / "video.json").read_text()); v["themeVersion"] = 1
        (d / "video.json").write_text(json.dumps(v))
        shutil.copy(self.theme / "theme.json", self.theme / "theme.draft.json")
        r = self.run_cli("promote", "--root", self.d)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("lesson-x", r.stdout)
        self.assertEqual(json.loads((self.theme / "theme.json").read_text())["version"], 2)
        self.assertFalse((self.theme / "theme.draft.json").exists())
    def test_cutlist_has_no_dashes(self):
        d = self.d / "lesson-x"
        self.run_cli("new", d, "--type", "walkthrough")
        r = self.run_cli("cutlist", d)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotRegex((d / "cut-list.md").read_text(), "[–—]")

if __name__ == "__main__":
    unittest.main()
