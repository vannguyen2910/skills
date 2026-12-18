# video.json

## Trường chung

| Trường | Nghĩa |
|---|---|
| `type` | `walkthrough` hoặc `explain` |
| `kicker`, `title`, `subtitle` | Chữ trên cover. `highlight`: các từ trong title được tô màu |
| `outro` | `title`, `highlight`, `lines` (vài dòng nhắc việc) |
| `sources` | `screen` (bắt buộc), `face`. Đường dẫn tính từ thư mục video |
| `blurRegions` | `{"tên": [x0, y0, x1, y1]}`, pixel trên khung 1920x1080 |
| `blurs` | `[["tên", bắt đầu, kết thúc]]`, giây của nguồn |
| `banned` | `[[bắt đầu, kết thúc]]`, giây của nguồn, không được vào video |
| `privacyNote` | Ghi chú riêng tư. Bắt buộc khi `blurs` và `banned` đều trống |
| `items` | Theo thứ tự trong video: trang phần `{"part": "Tên phần"}` hoặc một đoạn |
| `music` | Nhạc nền: `calm` (mặc định) hoặc `upbeat` (nhịp 112 BPM) |
| `themeVersion` | `render` tự ghi, không sửa tay |
| `faceOffset` | Giây cộng vào giờ `screen` để ra giờ `face` |
| `audioFrom` | `face` hoặc `screen`: lấy tiếng từ file nào (explain) |
| `silence` | `{"min": 1.5, "keep": 0.4}`: lặng dài hơn `min` giây thì rút còn `keep` |

## Một đoạn

| Trường | Nghĩa |
|---|---|
| `id` | Không trùng, ví dụ `s01` |
| `ranges` | `[[bắt đầu, kết thúc]]`, giây của `screen`, ghép lại theo thứ tự |
| `caption` | Chữ tiếng Anh của đoạn |
| `out` | Chỉ walkthrough, bắt buộc: độ dài đầu ra, tính bằng giây |
| `zoom` | `[[bắt đầu, kết thúc, mức, x, y]]` |
| `marks` | Nhãn, bốn dạng dưới đây |
| `face` | Explain: `br`, `bl`, `tr`, `tl` hoặc `none` cho riêng đoạn này |

Giờ của `zoom` và `marks` tính theo **giây của đoạn đầu ra**, toạ độ theo pixel nguồn. `zoom` và `marks` dùng cho đoạn walkthrough.

| Nhãn | Dạng |
|---|---|
| Bấm | `["click", t, x, y, "chữ"]` |
| Gõ | `["type", t, kéo dài, x, y, "chữ"]` |
| Chỉ vào một chỗ | `["tag", t, kéo dài, x, y, "chữ"]` |
| Khoanh khung | `["box", t, kéo dài, x, y, rộng, cao, "chữ"]` |

## Ví dụ walkthrough

```json
{"type": "walkthrough", "kicker": "Practice 1.1", "title": "Publish your folder", "highlight": ["folder"],
 "subtitle": "", "outro": {"title": "Your turn", "highlight": ["turn"], "lines": ["Check your live page"]},
 "sources": {"screen": "raw/screen.mp4"},
 "blurRegions": {"account": [0, 1030, 270, 1080]}, "blurs": [["account", 0, 90]], "banned": [[40, 55]],
 "items": [{"part": "Set up"},
   {"id": "s01", "caption": "Create a new folder", "ranges": [[10, 40]], "out": 10,
    "zoom": [[2, 6, 1.7, 990, 500]], "marks": [["click", 2.5, 968, 550, "New Folder"]]}]}
```

## Ví dụ explain

```json
{"type": "explain", "kicker": "Lesson 2", "title": "What is context", "highlight": ["context"],
 "subtitle": "", "outro": {"title": "Your turn", "highlight": ["turn"], "lines": []},
 "sources": {"screen": "raw/screen.mp4", "face": "raw/face.mp4"}, "faceOffset": 0, "audioFrom": "face",
 "silence": {"min": 1.5, "keep": 0.4}, "blurRegions": {}, "blurs": [], "banned": [],
 "privacyNote": "chỉ share cửa sổ slide, đã soát",
 "items": [{"part": "The idea"},
   {"id": "e01", "caption": "", "ranges": [[12.0, 48.2], [49.8, 95.0]], "face": "br"}]}
```
