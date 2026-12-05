import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from spec import SpecError, validate, duration, blur_windows, output_time, keep_ranges, resolve

def base(**kw):
    v = {"type": "walkthrough", "kicker": "Practice 1.1", "title": "T", "highlight": [], "subtitle": "s",
         "outro": {"title": "Live?", "highlight": [], "lines": ["a"]}, "sources": {"screen": "raw/screen.mp4"},
         "blurRegions": {"finder": [535, 250, 760, 715]}, "blurs": [["finder", 44.05, 66.5]], "banned": [[76, 81.5]],
         "privacyNote": "",
         "items": [{"part": "One"}, {"id": "s01", "caption": "c", "out": 12, "ranges": [[10, 40]], "zoom": [], "marks": []}]}
    v.update(kw)
    return v

class SpecTest(unittest.TestCase):
    def test_base_is_valid(self):
        validate(base())
    def test_banned_overlap_fails(self):
        self.assertRaisesRegex(SpecError, "s01", validate, base(banned=[[39.9, 41]]))
    def test_banned_touching_ok(self):
        validate(base(banned=[[40, 41]]))
    def test_mark_after_clip_end_fails(self):
        v = base(); v["items"][1]["marks"] = [["click", 12.5, 1, 1, "x"]]
        self.assertRaisesRegex(SpecError, "s01", validate, v)
    def test_zoom_after_clip_end_fails(self):
        v = base(); v["items"][1]["zoom"] = [[8, 13, 1.5, 1, 1]]
        self.assertRaisesRegex(SpecError, "s01", validate, v)
    def test_unknown_blur_region_fails(self):
        self.assertRaises(SpecError, validate, base(blurs=[["nope", 1, 2]]))
    def test_empty_privacy_needs_note(self):
        self.assertRaises(SpecError, validate, base(blurs=[], banned=[], privacyNote=""))
    def test_blur_clipped_to_range(self):
        v = base(blurs=[["finder", 5, 15], ["finder", 35, 99]])
        self.assertEqual([(s, e) for _, s, e in blur_windows(v, [10, 40])], [(0, 5), (25, 30)])
    def test_output_time_counts_cards_and_speed(self):
        self.assertAlmostEqual(output_time(base(), 25, {"intro": 4, "section": 3, "outro": 5}), 4 + 3 + 6)
    def test_output_time_outside_is_none(self):
        self.assertIsNone(output_time(base(), 500, {"intro": 4, "section": 3, "outro": 5}))
    def test_keep_ranges_shortens_long_silence(self):
        self.assertEqual(keep_ranges([0, 20], [[5, 10], [12, 13]]), [[0, 5.2], [9.8, 20]])
    def test_explain_duration_is_range_sum(self):
        self.assertEqual(duration({"ranges": [[0, 5], [8, 10]]}), 7)
    def test_explain_item_needs_no_out(self):
        validate(base(type="explain", items=[{"id": "e01", "ranges": [[0, 5]]}]))
    def test_resolve_numbers_parts_and_fills_duration(self):
        items = resolve(base())["items"]
        self.assertEqual((items[0]["number"], items[0]["of"], items[1]["duration"]), (1, 1, 12))

if __name__ == "__main__":
    unittest.main()
