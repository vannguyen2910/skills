import hashlib, subprocess, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from spec import SpecError
from media import probe, cut, detect_silence, sheets, grab
from music import make

def gen(path, audio=True, size="1920x1080"):
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s={size}:r=25:d=12"]
    if audio:  # tone with a hole from 4s to 8s
        cmd += ["-f", "lavfi", "-i", "sine=f=440:d=12", "-af", "volume=enable='between(t,4,8)':volume=0", "-c:a", "aac"]
    cmd += ["-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(path)]
    subprocess.run(cmd, check=True)

def video(kind="walkthrough", **kw):
    item = {"id": "s01", "ranges": [[0, 4], [6, 10]]}
    if kind == "walkthrough":
        item["out"] = 4
    v = {"type": kind, "title": "T", "outro": {}, "sources": {"screen": "raw/screen.mp4"}, "items": [item],
         "blurRegions": {"r": [0, 0, 400, 300]}, "blurs": [["r", 1, 3]], "banned": []}
    if kind == "explain":
        v["sources"]["face"] = "raw/face.mp4"
    v.update(kw)
    return v

class MediaTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.d = Path(cls.tmp.name) / "video thử 1"
        (cls.d / "raw").mkdir(parents=True)
        gen(cls.d / "raw/screen.mp4", audio=False)
        gen(cls.d / "raw/face.mp4", size="640x360")
    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()
    def setUp(self):
        subprocess.run(["rm", "-rf", str(self.d / "out")], check=True)

    def test_cut_walkthrough_speeds_to_out(self):
        cut(video(), self.d)
        p = probe(self.d / "out/public/s01.mp4")
        self.assertAlmostEqual(p["duration"], 4, delta=0.1)
        self.assertFalse(p["has_audio"])
    def test_cut_explain_keeps_audio_and_face(self):
        cut(video("explain"), self.d)
        p = probe(self.d / "out/public/s01.mp4")
        self.assertTrue(p["has_audio"])
        self.assertAlmostEqual(p["duration"], 8, delta=0.15)
        self.assertTrue((self.d / "out/public/s01_face.mp4").exists())
    def test_face_too_short_fails(self):
        self.assertRaisesRegex(SpecError, "face", cut, video("explain", faceOffset=5), self.d)
        self.assertRaisesRegex(SpecError, "face", cut, video("explain", faceOffset=-1), self.d)
    def test_banned_writes_nothing(self):
        self.assertRaises(SpecError, cut, video(banned=[[3.9, 5]]), self.d)
        self.assertFalse((self.d / "out/public").exists())
    def test_missing_source_fails(self):
        self.assertRaisesRegex(SpecError, "nope", cut, video(sources={"screen": "raw/nope.mp4"}), self.d)
    def test_detect_silence_finds_gap(self):
        [(s, e)] = detect_silence(self.d / "raw/face.mp4")
        self.assertAlmostEqual(s, 4, delta=0.2)
        self.assertAlmostEqual(e, 8, delta=0.2)
    def test_sheets_written(self):
        files = sheets(self.d / "raw/screen.mp4", self.d / "out/sheets", 0, 12, 1)
        self.assertEqual(len(files), 1)
        self.assertTrue(files[0].exists())
    def test_grab_pages(self):
        files = grab(self.d / "raw/screen.mp4", [1, 2, 3, 4, 5], self.d / "out/g.jpg", cols=2)
        self.assertTrue(files and all(f.exists() for f in files))
    def test_music_length(self):
        make(7, self.d / "out/bg.wav")
        self.assertAlmostEqual(probe(self.d / "out/bg.wav")["duration"], 7, delta=0.1)

class MusicTest(unittest.TestCase):
    def wav(self, *style):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "m.wav"
            make(2, out, *style)
            return out.read_bytes()

    def test_make_calm_is_unchanged(self):
        self.assertEqual(hashlib.sha256(self.wav()).hexdigest(), "4769bc62ad943f76b764b1d543e5e90574cc4a160bbd4623f57071c3c290ab65")

    def test_make_upbeat_differs_and_length(self):
        data = self.wav("upbeat")
        self.assertNotEqual(data, self.wav())
        self.assertEqual(len(data), 44 + 2 * 32000 * 2)

    def test_make_unknown_style_raises(self):
        with self.assertRaises(ValueError):
            self.wav("jazz")


if __name__ == "__main__":
    unittest.main()
