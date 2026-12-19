# Quay bằng Zoom

## Bật một lần trong cài đặt tài khoản (Recording)

- Cloud recording.
- "Record active speaker with shared screen" và "Record active speaker and shared screen separately" (cần cho dạng explain, để có file màn hình và file mặt riêng).
- Quay màn hình ở 1920x1080 nếu máy cho phép.

Tên và vị trí các tuỳ chọn có thể khác theo gói tài khoản. Quay thử 1 phút và tải về xem có đủ hai file không trước khi quay thật.

## Trước khi quay

- Tắt thông báo, đóng chat và email.
- Đóng cửa sổ có tên học viên, file riêng, dashboard.
- Dùng tài khoản hoặc folder demo nếu được.
- Share đúng một cửa sổ khi có thể, thay vì cả màn hình.
- Điền sẵn mọi chỗ trống trong prompt mẫu (ví dụ `[Project Name]`), nếu không video sẽ dừng ở câu công cụ AI hỏi lại.
- Làm sai thì dừng hai giây rồi làm lại, đoạn hỏng sẽ được cắt.

## Đưa file cho phiên dựng

Tải từ Zoom về máy, đặt vào `raw/`: `screen.mp4`, và `face.mp4` cho dạng explain (hoặc đổi đường dẫn trong `sources`). Nếu chỉ có một file Zoom đã ghép sẵn thì để làm `screen`, video sẽ không có khung mặt riêng.

Quay local mà chỉ thấy file `.zoom` thì mở file đó để Zoom chuyển sang MP4. Quay thành nhiều đoạn thì ghép lại thành một file trước khi đặt vào `raw/`.

Hai file lệch giờ thì chỉnh `faceOffset`: số giây cộng vào giờ của `screen` để ra giờ tương ứng trong `face`.
