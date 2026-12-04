# Slide thảo luận

Slide dừng giữa buổi để lớp nói qua lại (chốt 2026-12-04, dựng từ Lesson 2 của AI Design Workflow). Không phải quiz: không kiểm tra kiến thức, không có đáp án đúng. Quiz theo [quick-check.md](quick-check.md).

## Quy trình

1. Đọc deck đang chạy, liệt kê các chỗ chuyển phần và chỗ đã có quiz hay activity.
2. Đề xuất bảng: chỗ dừng (sau slide nào), kiểu, câu trên slide. Mỗi chỗ đưa hai phương án A và B khác kiểu. **Chưa sửa deck.**
3. Winnie chọn (cả một cột hoặc trộn từng điểm).
4. Dựng slide từ `templates/discussion.html`, lint, xem bố cục, lưu deck.
5. Thêm mục vào slide outline, sửa `slide_count`. Hỏi Winnie có ghi vào lesson không (Lesson 2: không).
6. Báo lại: số phút thêm vào buổi, và nên ẩn slide nào trước nếu thiếu giờ.

## Chỗ đặt

- Đặt ở chỗ chuyển phần: câu hỏi mở ra đúng vấn đề mà slide kế tiếp trả lời.
- Một buổi 90 phút: đề xuất khoảng 3 đến 5 chỗ.
- Không đặt sát quiz, activity khác hay slide nền đậm.

## Kiểu câu hỏi

Một deck không dùng một kiểu hai lần liền. Đừng lặp khuôn "có X rồi, làm gì tiếp".

| Kiểu | Ví dụ |
|---|---|
| Câu hỏi mở | Nếu hôm nay bạn nhờ AI giúp một việc cho sản phẩm, AI cần biết những gì trước? |
| So với thực tế | Ở công ty bạn, khi hai người chọn hai hướng khác nhau, ai quyết định và dựa vào đâu? |
| Phản biện | “Có AI rồi, cho AI đóng vai người dùng là đủ, khỏi phỏng vấn.” Bạn đồng ý hay không? |
| Đoán trước | Brief chỉ có một câu. Bạn đoán còn thiếu mấy thứ cần hỏi lại? |
| Kể chuyện | Kể một điều người dùng nói khiến bạn bất ngờ nhất. |
| Chọn phe | Chỉ có một tuần: phỏng vấn 5 người hay khảo sát 200 người? |
| Đóng vai | Bạn đóng vai PM đưa brief, lớp hỏi lại. |
| Tình huống khó | Transcript còn tên và số điện thoại, mai phải nộp insight. Bạn có đưa cho AI không? |

## Câu hỏi

- Một tiêu đề ngắn (vừa một dòng) và một câu. Không card, không kicker, không thời lượng, không click reveal.
- Hỏi được cả người không phải designer. Lớp có product, nên viết "bạn", "team bạn", "hai người", không viết "hai designer".
- Câu đơn giản, trả lời được từ việc của chính họ. Winnie đã bỏ hai câu bắt lớp đoán hoặc phải nhớ lại chuyện khó ("Brief thiếu mấy thứ?", "Điều làm bạn bất ngờ").
- Câu nào đọc lên phải giải thích thêm thì viết lại.

## Speaker notes

Theo thứ tự, mỗi ý một đoạn:

1. Câu dẫn từ phần vừa dạy (bỏ được nếu slide ở đầu buổi).
2. Câu hỏi trên slide và cách trả lời (gõ chat, chọn A/B, bật mic).
3. "Câu trả lời hay gặp:" 3 đến 5 gạch đầu dòng, để người dạy có cái đáp lại.
4. "Hỏi tiếp:" một câu giữ cuộc trò chuyện.
5. Câu chuyển sang slide sau.

## Slide outline

```markdown
### MILESTONE · Discussion: <tiêu đề>
- Title: <tiêu đề>
- On-slide:
  - Sub: <câu hỏi>
- Kiểu thảo luận: <kiểu>
- Speaker notes:
  - <các đoạn theo thứ tự trên>
- 🎨 Visual hint: Nền tím; line-art hai người trò chuyện, ký hiệu trong bong bóng theo nội dung.
```

Slide thảo luận thay activity mở đầu thì giữ tên mục `### MILESTONE · Activity`.
