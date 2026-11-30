---
name: "review-submission"
description: "Grade and give feedback on a UI/UX/Product design student's homework (Figma link, images, site URL, PDF) against a rubric, with quoted evidence. Use for 'chấm bài', 'review homework', 'review bài nộp', 'feedback bài tập'."
---

# Review submission

Người dùng skill là người chấm (mentor, giảng viên) và là người gửi feedback. Skill này chuẩn bị bản chấm và bản nhận xét để người chấm duyệt. Nó không sửa bài của học viên và không tự gửi gì cho học viên.

Đọc trước:
- `references/rubric.md`: tiêu chí, mức, quy tắc chấm.
- `references/report-template.md`: khuôn report và cách viết nhận xét.

## 1. Nhận bài

Cần ba thứ. Thiếu thì hỏi người chấm, một câu gộp cả ba:
- **Bài nộp:** link Figma, ảnh, URL site hoặc prototype, PDF. Có thể nhiều loại cùng lúc.
- **Đề bài:** homework yêu cầu gì, deliverable nào.
- **Giai đoạn:** học viên đang ở buổi nào hoặc trình độ nào.

Không có đề bài thì chấm theo kỳ vọng chung của một bài UI/UX ở trình độ người chấm nêu, và ghi rõ điều đó trong report.

## 2. Thu thập

Xem hết bài trước khi chấm. Đặt mã S1, S2... cho từng màn hình theo thứ tự flow để trích dẫn.

| Loại | Cách xem |
|---|---|
| Link Figma | Figma MCP: làm theo hướng dẫn của server, chụp từng frame chính và đọc cấu trúc layer. Không mở được (file riêng tư, thiếu quyền) thì nhờ người chấm mở quyền xem hoặc export ảnh |
| Ảnh | Đọc trực tiếp từng file |
| URL site hoặc prototype | Mở trong trình duyệt, đọc trang và chụp màn hình, đi thử flow chính. Không đăng nhập, không gửi form, không nhập dữ liệu thật |
| PDF | Đọc theo trang |

Chỉ mở link người chấm đưa. Không gửi nội dung bài nộp cho dịch vụ nào khác ngoài việc đọc nó.

## 3. Đối chiếu đề bài

Lập bảng deliverable đề yêu cầu so với cái đã nộp. Thiếu phần nào ghi rõ.

## 4. Chấm

Theo `references/rubric.md`. Trước hết xác định bài có giao diện hay bài quy trình để chọn bộ tiêu chí, ghi lựa chọn đó vào report. Tiêu chí đề không yêu cầu thì N/A. Bài nhiều màn hình có thể chạy một skill heuristic evaluation cho tiêu chí D nếu có cài.

Tìm vấn đề, không xác nhận bài ổn. Không làm tròn điểm lên.

## 5. Chọn ưu tiên

Chọn tối đa 3 việc ảnh hưởng người dùng nhiều nhất. Lỗi nhỏ còn lại để ở bảng điểm, không đưa vào nhận xét gửi học viên.

## 6. Viết report

Theo `references/report-template.md`. Phần 2 theo hướng dẫn giọng văn của người chấm nếu có.

Tên file: `<YYYY-MM-DD>-<tên-homework>.md` (ngày lấy từ `date +%F`), trùng tên thì thêm `-2`, `-3`.

Lưu ở chỗ người chấm chỉ. Chưa có chỉ dẫn thì lưu vào scratchpad của session và báo đường dẫn, kèm lời nhắc là scratchpad có thể bị xoá. Không lưu vào repo chứa skill hay repo code, vì bài của học viên không được lẫn vào code. Report không ghi tên học viên, gọi là "học viên".

## 7. Báo lại

Trong chat: đường dẫn report, kết luận, 3 việc ưu tiên, những gì không kiểm tra được, và nhắc rằng rubric đang là v0.1 nháp.
