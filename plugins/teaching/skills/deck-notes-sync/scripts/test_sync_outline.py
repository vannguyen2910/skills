#!/usr/bin/env python3
"""Run: python3 test_sync_outline.py"""
import json, pathlib, subprocess, sys, tempfile, unittest

SCRIPT = pathlib.Path(__file__).with_name("sync_outline.py")

def slide(title, body, notes):
    return f'<section class="slide"><h1>{title}</h1><p>{body}</p><aside>{notes}</aside></section>'

OUTLINE = """---
slide_count: 4
---

## Slides

### COVER
- Title: Cover *page*
- On-slide:
  - Welcome everyone
- Speaker notes:
  - Chào lớp
- 🎨 Visual hint: Ảnh

---

## 1. Ideas

---

### DEFINITION · Sketch
- Title: Sketch
- On-slide:
  - Draw boxes and labels
- Câu hỏi hay gặp: Có cần vẽ đẹp không?
- Speaker notes:
  - Notes cũ
- 🎨 Visual hint: Bảng

---

### COMPARE · Need or solution
- Title: Need or solution?
- On-slide:
  - Hungry people versus banner
- Speaker notes:
  - So sánh

---

### FLOW · User flow
- Title: User flow
- On-slide:
  - Steps on a path
- Speaker notes:
  - Notes chỉ có trong outline

---
"""

class SyncOutline(unittest.TestCase):
    def setUp(self):
        self.dir = pathlib.Path(tempfile.mkdtemp())
        self.md = self.dir / "outline.md"
        self.md.write_text(OUTLINE, encoding="utf-8")
        self.deck(["cover", "sketch", "mistakes", "flow"], {
            "cover": slide("Cover <em>page</em>", "Welcome everyone", "- Chào lớp"),
            "sketch": slide("Sketch", "Draw boxes &amp; labels<br>on paper</p><p style=\"font-family:'Material Symbols Rounded'\">account_tree", "- Notes **mới**<br><br>1. Bước một"),
            "mistakes": slide("Common mistakes", "Blurry photo", "- Ảnh mờ"),
            "flow": slide("User flow", "Steps on a path", ""),
        })

    def deck(self, order, slides=None):
        (self.dir / "slides").mkdir(exist_ok=True)
        (self.dir / "deck.json").write_text(json.dumps({"order": order}))
        for k, v in (slides or {}).items():
            (self.dir / "slides" / f"{k}.html").write_text(v, encoding="utf-8")

    def run_it(self, *args, code=0):
        r = subprocess.run([sys.executable, str(SCRIPT), str(self.dir), str(self.md), *args], capture_output=True, text=True)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def text(self):
        return self.md.read_text(encoding="utf-8")

    def test_report_only_does_not_write(self):
        out = self.run_it()
        self.assertEqual(self.text(), OUTLINE)
        self.assertIn("NEW mistakes", out)
        self.assertIn("GONE COMPARE · Need or solution", out)
        self.assertIn("NOTES sketch", out)
        self.assertNotIn("NOTES cover", out)
        self.assertNotIn("MOVED", out)
        self.assertIn("on paper", out)  # text on the slide that the outline lacks
        self.assertNotIn("account_tree", out)  # icon name, not text

    def test_write(self):
        self.run_it("--write")
        t = self.text()
        live, gone = t.split("## Không có trong deck hiện tại")
        self.assertIn("### COMPARE · Need or solution", gone)
        self.assertIn("  - So sánh", gone)
        self.assertIn("- Status: Không có trong deck hiện tại, giữ ở đây để dùng lại", gone)
        self.assertNotIn("Need or solution", live)
        self.assertLess(live.index("(`sketch`)"), live.index("(`mistakes`)"))
        self.assertLess(live.index("(`mistakes`)"), live.index("(`flow`)"))
        self.assertIn("- Slide: 4 (`flow`)", live)
        self.assertIn("  - Notes **mới**\n  1. Bước một\n- 🎨 Visual hint: Bảng", live)
        self.assertIn("- Câu hỏi hay gặp: Có cần vẽ đẹp không?", live)
        self.assertIn("  - Notes chỉ có trong outline", live)  # deck has no notes: keep the outline's
        self.assertIn("## 1. Ideas\n\n---\n\n### DEFINITION", live)

    def test_write_twice_changes_nothing(self):
        self.run_it("--write"); once = self.text()
        self.run_it("--write")
        self.assertEqual(self.text(), once)

    def test_reorder(self):
        self.deck(["cover", "flow", "sketch", "mistakes"])
        out = self.run_it("--write")
        t = self.text()
        self.assertLess(t.index("(`flow`)"), t.index("(`sketch`)"))
        self.assertIn("MOVED", out)
        self.assertIn("## 1. Ideas", t)

    def test_missing_slide_file_stops_without_writing(self):
        self.deck(["cover", "sketch", "mistakes", "flow", "absent"])
        self.assertIn("absent", self.run_it("--write", code=1))
        self.assertEqual(self.text(), OUTLINE)

    def test_same_title_is_not_matched_when_content_differs(self):
        # a gone slide must not swallow a new one just because one word is shared
        self.deck(["cover", "sketch", "mistakes", "flow"], {"mistakes": slide("Need", "Photo dark pen", "- x")})
        out = self.run_it()
        self.assertIn("NEW mistakes", out); self.assertIn("GONE COMPARE · Need or solution", out)

    def test_image_only_slide_is_matched_by_its_notes(self):
        self.md.write_text(OUTLINE + """
### IMAGE · Hub page
- Title: (không có, ảnh tràn slide)
- Speaker notes:
  - Đây là bên trong một card của hub
  - 1. Bảng đầu trang

  > nếu bỏ cột quote thì sao?

---
""", encoding="utf-8")
        self.deck(["cover", "sketch", "mistakes", "flow", "page"], {"page":
            '<section><img src="x" alt="A page"><aside>- Đây là bên trong một card của hub<br><br>1. Bảng đầu trang<br><br>Câu hỏi cho lớp: Nếu bỏ cột quote thì sao?</aside></section>'})
        out = self.run_it()
        self.assertNotIn("NEW page", out)
        self.assertNotIn("NOTES page", out)  # "> ..." is how older outlines write the class question

if __name__ == "__main__":
    unittest.main()
