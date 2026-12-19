# Soát chỗ riêng tư

## Chỗ đã từng lộ

- Cột bên trái của Finder.
- Hộp chọn folder, kể cả tên file credentials trong đó.
- Tên tài khoản ở góc app.
- Trang chủ GitHub liệt kê repo private, hiện cả trong một hai giây trước khi chuyển trang.
- GitHub Desktop hiện tên file và tên học viên của repo khác.
- Menu plugin, dashboard của công cụ AI.
- Danh sách folder mở gần đây.
- Tên model, chi phí và mức dùng ở góc công cụ AI.
- Khung webcam Zoom, popup thông báo (ví dụ Google Drive).

## Cách làm

1. Đoạn không thể che: ghi vào `banned`. `cut` dừng nếu một đoạn chạm khoảng cấm.
2. Đoạn che được: thêm khung vào `blurRegions` (pixel của nguồn đã đưa về 1920x1080) và thời điểm theo giây của nguồn vào `blurs`.
3. Hộp chọn folder thì che cả hộp, không chỉ cột bên trái. Cửa sổ đổi chỗ hoặc đổi cỡ thì thêm vùng riêng. Cho dư vài giây ở hai đầu mỗi vùng mờ. Xem frame ở lúc cửa sổ đang mở ra và đang đóng.
4. Không có gì cần che thì để trống và ghi lý do vào `privacyNote`.
5. Sau `render`, chạy `check`: tấm `blurs_*.jpg` chỉ lấy frame ở hai mép mỗi vùng mờ. Chỗ lộ nằm ngoài danh sách thì tấm này không thấy được, nên vẫn phải xem lại bằng `sheets` trên video đã xuất hoặc để giảng viên xem hết.

Mặt và giọng của người khác trong buổi Zoom cũng cần được họ đồng ý hoặc cắt bỏ.
