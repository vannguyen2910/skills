---
name: "teaching-video"
description: "Dựng hoặc sửa video dạy học từ bản ghi Zoom: làm mẫu practice (cắt, tăng tốc, zoom, nhãn bấm, che chỗ riêng tư) hoặc giải thích khái niệm bằng slide có mặt giảng viên. Dùng khi nói 'dựng video', 'edit video dạy học', 'video Zoom', 'đổi style video'."
---

# teaching-video

Mỗi video là một thư mục có `video.json` (trong repo khoá học: `lessons/<lesson>/demo/<tên video>/`). Code dựng và theme nằm trong skill này, nên không viết lại code cho từng video.

`V` là `python3 "<thư mục skill>/scripts/video.py"`. Máy mới chạy `V setup` một lần (cài Remotion vào `~/.cache/teaching-video`).

## Hai dạng

- `walkthrough`: quay màn hình làm mẫu, không lời, có nhạc nền, mỗi đoạn tăng tốc về độ dài `out`.
- `explain`: Zoom ghi riêng shared screen và mặt, giữ giọng nói, chỉ cắt nhẹ, mặt nằm trong khung tròn.

Chữ trên video để tiếng Anh. Không phụ đề chạy theo lời, không giọng AI.

## Các bước

1. `V new <thư mục> --type walkthrough|explain`, chép file Zoom vào `raw/`.
2. `V sheets <thư mục>` (thêm `--from --to --step` khi cần xem kỹ), rồi đọc các tấm trong `out/sheets/`. Trước lần render đầu, xem nguồn từng giây (`--step 1`) và cắt cả chỗ bấm nhầm (sai folder, sai file, bôi đen chữ) lẫn đoạn chờ dư, không chỉ chỗ riêng tư.
3. Explain: `V silence <thư mục>` để lấy `ranges` đã rút khoảng lặng. Đoạn khác chỉ cắt khi giảng viên ghi thời điểm.
4. Đề xuất danh sách đoạn, phần và chỗ cần che cho giảng viên duyệt, rồi điền `video.json`.
5. `V cut <thư mục>`, xem lại đoạn đã cắt để đặt zoom và nhãn, rồi `V render <thư mục>`.
6. `V check <thư mục>`, mở từng tấm trong `out/check/`, sửa chỗ lệch và render lại. `check` không thấy hết, nên soát thêm video đã xuất, mỗi giây một khung.
7. `V cutlist <thư mục>`.

## Cần đọc file nào

| Việc | Đọc |
|---|---|
| Trước buổi quay, hoặc lấy file từ Zoom | [zoom-recording.md](references/zoom-recording.md) |
| Chọn đoạn, vùng mờ, soát trước khi giao | [privacy.md](references/privacy.md) |
| Viết hoặc sửa `video.json` | [video-json.md](references/video-json.md) |
| Đổi màu, chữ, thời lượng card, khung mặt, nhạc | [theme.md](references/theme.md) |

## Đổi style

Chép `theme/theme.json` thành `theme/theme.draft.json` trong repo skills gốc (không sửa bản cache của plugin). Sau đó `V preview --draft`, rồi `V render <một video> --draft` và `V check <video đó> --draft`. Giảng viên ưng thì `V promote --root <repo khoá học>` và render lại các video được liệt kê. Chưa ưng thì sửa tiếp hoặc xoá bản nháp.

## Quy tắc cứng

1. Không commit `raw/` và `out/`. Không đưa file Zoom gốc cho học viên.
2. Không ghi passcode Zoom vào bất kỳ file nào.
3. Luôn chạy `check` trước khi giao, và nói rõ phần nào chưa xem (frame tĩnh không thay được việc xem hết video và nghe nhạc).
4. Không tự đăng hay gửi video đi đâu.
5. Thời điểm và toạ độ phải lấy từ frame đã xem, không đoán.
