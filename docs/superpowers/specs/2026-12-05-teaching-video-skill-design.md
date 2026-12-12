# Design: skill `teaching-video`

Ngày: 2026-12-05. Trạng thái: chờ Winnie duyệt.

## Mục đích

Đóng gói cách dựng video dạy học đã làm với Practice 1.1 thành một skill trong plugin `teaching`, để các video sau:

- tốn ít token,
- nhìn nhất quán nhờ chung template và reference,
- đổi style dễ, thử trên một video trước rồi mới áp cho cả loạt.

## Hai dạng video

| | `walkthrough` (làm mẫu practice) | `explain` (giải thích khái niệm) |
|---|---|---|
| Nguồn | Zoom cloud, quay màn hình | Zoom cloud, file shared screen và file active speaker ghi riêng |
| Giọng | Không lời, nhạc nền nhỏ | Winnie nói tiếng Việt, chỉ có nhạc ở cover, section, khung kết |
| Trên hình | Chú thích từng bước, zoom, nhãn bấm, nhãn gõ | Slide, mặt trong khung tròn ở góc, tên phần. Không phụ đề theo lời |
| Cắt | Theo danh sách đoạn, tăng tốc | Cắt nhẹ: đầu, cuối, rút khoảng lặng dài. Đoạn khác chỉ cắt khi Winnie ghi thời điểm |

Chữ trên video để tiếng Anh ở cả hai dạng. Dùng chung: cover, section, khung kết, màu, font, nhạc, cách che chỗ riêng tư.

## Không làm

- Phụ đề chạy theo lời nói, giọng AI, clone giọng.
- Tự cắt câu nói vấp dựa trên transcript.
- Clip dọc cho mạng xã hội.
- Tự đăng hay gửi video đi đâu.
- Tự động nhận ra chỗ bấm hoặc chỗ riêng tư.

## Các cách đã cân nhắc

| Cách | Được | Mất |
|---|---|---|
| **A. Một bộ máy dựng chung, mỗi video một file mô tả** (đã chọn) | Đổi style một chỗ, ít token, nhất quán | Dựng ban đầu tốn công hơn, sửa bộ máy có thể ảnh hưởng video cũ |
| B. Chép template vào từng video | Video cũ không bị ảnh hưởng | Đổi style phải sửa từng bản |
| C. Chỉ viết hướng dẫn, mỗi lần viết lại code | Làm skill nhanh | Tốn token, các clip dễ lệch nhau |

Winnie chọn A.

## Cấu trúc

```
skills/plugins/teaching/skills/teaching-video/
  SKILL.md                 các bước, ngắn
  references/
    zoom-recording.md      cài đặt Zoom và checklist trước khi quay
    privacy.md             những chỗ hay lộ và cách soát
    video-json.md          các trường của file mô tả, kèm ví dụ cho hai dạng
    theme.md               đổi style: trường nào đổi cái gì
  theme/
    theme.json             theme chính
    theme.draft.json       chỉ có khi đang thử style mới
  engine/                  Remotion: package.json, src/ (cover, section, outro,
                           bước walkthrough, bước explain, nhãn, khung mặt)
  scripts/
    video.py               một cửa vào, các lệnh ở dưới
    music.py               tạo nhạc nền

<repo khoá học>/lessons/<lesson>/demo/<tên video>/
  video.json               mọi thứ riêng của video này
  raw/                     file Zoom gốc, không commit
  out/                     mp4, tấm frame, tấm xem trước, không commit
  cut-list.md              sinh ra từ video.json
```

## `video.json`

Một file giữ toàn bộ phần riêng: dạng video, tên, các phần, từng đoạn (file nguồn, khoảng thời gian, độ dài đầu ra, chú thích), cửa sổ zoom, nhãn (bấm, gõ, khung, chỉ), vùng làm mờ kèm khoảng thời gian, khoảng cấm đưa vào video, phiên bản theme của lần render gần nhất.

Thời gian zoom và nhãn tính theo giây của đoạn đầu ra, toạ độ theo pixel nguồn, như bản Practice 1.1.

## Theme

`theme.json` giữ màu, font, kiểu và chữ cố định của cover, section, outro, kiểu nhãn và con trỏ, vị trí và cỡ khung mặt, âm lượng nhạc, số phiên bản. Giá trị đầu tiên lấy đúng từ video Practice 1.1 bản 2.

Đổi style:

1. Chép thành `theme.draft.json` và sửa.
2. `preview` xuất một tấm gồm cover, section, một khung có đủ các loại nhãn, khung mặt, khung kết.
3. `render --draft` dựng thử một video, ghi ra file riêng, không đè bản cũ.
4. Winnie ưng thì `promote`: bản nháp thành theme chính, tăng phiên bản, liệt kê video còn ở phiên bản cũ để render lại.
5. Không ưng thì sửa tiếp hoặc xoá bản nháp.

Đổi bố cục mà theme không chứa được thì sửa `engine/`, rồi cũng đi qua bước 2 và 3.

## Lệnh của `video.py`

| Lệnh | Việc |
|---|---|
| `setup` | Cài Remotion một lần vào thư mục cố định ngoài repo (`~/.cache/teaching-video`) |
| `new` | Tạo thư mục video và `video.json` mẫu theo dạng |
| `sheets` | Gom frame của nguồn thành ít tấm ảnh, có giờ và lưới toạ độ, để đọc nhanh |
| `silence` | Dạng explain: đề xuất danh sách đoạn giữ lại sau khi bỏ khoảng lặng dài |
| `cut` | Cắt, tăng tốc, làm mờ. Dừng ngay nếu đoạn nào chạm khoảng cấm |
| `preview` | Tấm xem trước style |
| `render` | Xuất mp4 |
| `check` | Tấm frame tại mỗi nhãn, mỗi card, và mép của mỗi vùng làm mờ |
| `cutlist` | Sinh `cut-list.md` |
| `promote` | Đưa theme nháp thành theme chính |

## Cách tiết kiệm token

- Code dựng và script không viết lại, mỗi video chỉ viết `video.json`.
- `SKILL.md` ngắn, chỉ đọc reference khi cần.
- `sheets` và `check` thay cho việc đọc từng frame.
- Việc đọc frame vẫn là phần tốn nhất. Chưa đo được giảm bao nhiêu.

## Riêng tư

- Không đưa file Zoom gốc cho lớp, không commit `raw/`.
- `video.json` phải có mục vùng làm mờ và khoảng cấm. Để trống thì ghi rõ lý do.
- Trước khi giao video, luôn chạy `check` và nói rõ phần nào chưa xem.
- `privacy.md` liệt kê chỗ đã từng lộ: cột bên Finder, hộp chọn folder, tên tài khoản, trang chủ GitHub có repo private, GitHub Desktop, menu plugin.
- Passcode Zoom không bao giờ ghi vào file.

## Xong khi nào

- Dựng lại Practice 1.1 bằng skill (chuyển cấu hình hiện tại sang `video.json`) ra video giống bản 2: cùng độ dài, cùng chỗ che, cùng nhãn.
- Sửa một màu trong theme nháp, `preview` thấy ngay, theme chính không đổi cho tới khi `promote`.
- Dạng `explain` chạy được từ đầu đến cuối trên đoạn video thử tự tạo. **Chưa kiểm được với bản ghi Zoom thật** cho tới khi Winnie quay buổi đầu tiên.
- Script có kiểm tra nhỏ cho phần tính đoạn cắt và khoảng cấm.

## Tự quyết (Winnie xem lại)

- Tên skill: `teaching-video`.
- Remotion cài ở `~/.cache/teaching-video`, vì scratchpad bị xoá và không nên đưa `node_modules` vào repo.
- Theme nằm trong repo skills, sửa ở repo gốc chứ không sửa bản cache của plugin.
- `out/` và `raw/` không commit.
- Khoảng lặng dài mặc định: trên 1,5 giây thì rút còn 0,4 giây, đổi được trong `video.json`.
- Explain mà chỉ có file Zoom đã ghép sẵn: vẫn dựng được, nhưng không có khung mặt riêng.
- Zoom có tải được file shared screen và active speaker riêng hay không còn tuỳ cài đặt tài khoản. Cần bật tuỳ chọn ghi riêng trước buổi quay đầu và thử một đoạn ngắn.
- Dạng explain, ranh giới giữa các phần: Winnie ghi thời điểm, hoặc mình đề xuất từ tấm frame rồi Winnie duyệt.
- Khung mặt mặc định hình tròn ở góc dưới bên phải. `video.json` đổi được góc cho đoạn nào bị che chữ trên slide, và có trường chỉnh lệch giờ giữa hai file Zoom.
- Bản Practice 1.1 hiện có chuyển vào `lessons/01-design-process-with-ai/demo/practice-1.1/`, `README.md` của thư mục `demo/` đó cập nhật theo.
