# Rubric chấm homework UI/UX/Product design

Bản v0.1 nháp, chưa hiệu chỉnh trên bài thật. Người chấm duyệt và sửa cho hợp chương trình của mình trước khi dùng chính thức.

## Cách chấm

- Mỗi tiêu chí cho 1 trong 4 mức. Tiêu chí đề bài không yêu cầu thì ghi **N/A**, không tính vào tổng.
- Chấm theo **kỳ vọng của đề bài và giai đoạn khoá học**, không theo chuẩn designer senior. Ghi kỳ vọng đó ở đầu report trước khi chấm.
- Mỗi điểm phải kèm bằng chứng: mã màn hình (S1, S2...) và chỗ cụ thể. Không có bằng chứng thì không được cho mức 3 hay 4.
- Thiếu phần đề bài yêu cầu thì tiêu chí liên quan nhận mức 1, ghi "không có trong bài nộp".
- Không xem được (link hỏng, file khoá quyền) thì ghi **Không chấm được**, kèm lý do. Không đoán.
- Không làm tròn lên cho dễ nghe. Phân vân giữa hai mức thì chọn mức thấp và ghi điều còn thiếu để lên mức trên.

## Các mức

| Mức | Tên | Nghĩa |
|---|---|---|
| 1 | Chưa đạt | Thiếu, hoặc sai đến mức người dùng không hoàn thành được việc |
| 2 | Đang hình thành | Có làm, nhưng lỗi rõ ở nhiều chỗ hoặc làm theo cảm tính |
| 3 | Đạt | Đúng kỳ vọng của đề, lỗi nhỏ, không chặn người dùng |
| 4 | Vượt kỳ vọng | Đạt và có lý do rõ, xử lý cả trường hợp đề không nhắc tới |

## Chọn bộ tiêu chí

Bài nộp chia hai loại. Chọn theo deliverable của đề, không theo định dạng file:

| Loại | Ví dụ | Tiêu chí dùng |
|---|---|---|
| Bài có giao diện | wireframe, mockup, prototype, site | Chung + Giao diện (A đến I) |
| Bài quy trình | research plan, affinity map, persona, journey map, opportunity map, HMW, Crazy 8s, concept sketch | Chung + Quy trình (A, B, H, I, J, K, L) |

Một bài có cả hai (ví dụ case study) thì dùng cả hai bộ. Tiêu chí của bộ không dùng thì không ghi vào bảng điểm.

## Tiêu chí chung

### A. Bám đề

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Giải bài toán khác, hoặc thiếu deliverable chính | Đủ deliverable nhưng lệch trọng tâm đề | Đúng bài toán, đủ deliverable | Đúng bài toán, có thêm phần làm rõ phạm vi hoặc giả định |

### B. Hiểu người dùng và vấn đề

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Không nói người dùng là ai, cần gì | Có nhắc người dùng nhưng chung chung ("mọi người", "người trẻ") | Nêu rõ người dùng, bối cảnh, mục tiêu chính | Có bằng chứng (research, dữ liệu, quan sát) và thiết kế bám theo nó |

## Tiêu chí cho bài có giao diện

### C. Flow và cấu trúc thông tin

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Không đi hết được việc chính, hoặc thiếu bước | Đi được nhưng thừa bước, lạc hướng, điều hướng khó đoán | Việc chính đi thẳng, nhóm nội dung hợp lý | Flow gọn, có lối quay lại và lối thoát, đã cân nhắc flow phụ |

### D. Usability

Dùng 10 heuristic của Nielsen làm ống kính. Bài nhiều màn hình có thể chạy một skill heuristic evaluation để soi kỹ nếu có cài.

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Có lỗi chặn người dùng (không biết bấm gì, mất dữ liệu, không có phản hồi) | Nhiều lỗi vừa: thiếu trạng thái, nhãn mơ hồ, thiếu nhất quán | Có phản hồi, nhãn rõ, lỗi còn lại là nhỏ | Có cả trạng thái rỗng, lỗi, đang tải, và phòng lỗi trước khi xảy ra |

### E. Visual

Hierarchy, layout, spacing, typography, màu.

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Không thấy đâu là chính, chữ hoặc màu cản việc đọc | Có hierarchy nhưng spacing, căn lề, cỡ chữ lộn xộn | Hierarchy rõ, spacing và typography theo một hệ | Visual hỗ trợ đúng việc chính, nhất quán trên mọi màn hình |

### F. Component và tính nhất quán

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Cùng một thứ mà mỗi màn hình một kiểu | Có component nhưng dùng không đều, nhiều biến thể lạ | Component dùng lại nhất quán, đặt tên được | Có trạng thái component (default, hover, disabled, error) và quy tắc dùng |

### G. Accessibility

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Chữ không đọc được, chỉ dùng màu để báo trạng thái | Một vài chỗ tương phản thấp, vùng chạm nhỏ | Tương phản, cỡ chữ, vùng chạm đạt mức cơ bản | Có tính tới screen reader, thứ tự focus, chữ phóng to |

## Tiêu chí chung (tiếp)

### H. Lý giải quyết định

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Không giải thích vì sao | Giải thích bằng sở thích ("mình thấy đẹp") | Nêu lý do gắn với người dùng hoặc mục tiêu | So sánh phương án, nói rõ đánh đổi và vì sao chọn |

### I. Trình bày

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Người chấm không tìm được bài hoặc không biết xem theo thứ tự nào | File lộn xộn, tên frame, layer khó hiểu | Sắp theo thứ tự flow, có nhãn, xem được ngay | Kể thành câu chuyện: vấn đề, quá trình, kết quả, việc tiếp theo |

## Tiêu chí cho bài quy trình

### J. Logic giữa các tầng

Mỗi tầng phải truy ngược được về tầng trên: observation lên insight, insight lên opportunity, opportunity lên outcome, solution lên opportunity.

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Các tầng bị lẫn: outcome là solution, insight là tính năng, hoặc không có tầng giữa | Đủ tầng nhưng có nhánh không truy ngược được (tầng trên không bao được tầng dưới) | Mọi nhánh truy ngược được, mỗi tầng đúng loại của nó | Có tách sub-opportunity hoặc nhóm con khi một mục quá lớn, outcome đo được |

### K. Evidence

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Không có evidence, hoặc toàn phỏng đoán ("user sẽ...") | Có evidence nhưng gộp chung nhiều mục, hoặc trộn với solution | Mỗi mục có evidence riêng, tách quan sát khỏi diễn giải | Ghi nguồn (ai, bao nhiêu người) và nói rõ chỗ nào còn là giả định |

### L. Độ rộng ý tưởng

Chỉ dùng cho bài ideation (opportunity map có solution, HMW, Crazy 8s, concept). Bài khác ghi N/A.

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| Mỗi vấn đề một ý, hoặc ý chỉ là nhắc lại vấn đề | Nhiều ý nhưng cùng một hướng (cùng một chỗ trên giao diện, cùng một kiểu can thiệp) | Có ít nhất hai hướng khác nhau cho các vấn đề chính | Có ý ngoài giao diện (quy trình, thông báo, kênh khác) và có lý do chọn ý nào trước |

## Tổng điểm

Không cộng thành một con số. Báo bảng điểm của các tiêu chí đã dùng, rồi kết luận một trong ba:
- **Đạt:** không tiêu chí nào ở mức 1, phần lớn ở mức 3 trở lên.
- **Cần sửa rồi nộp lại:** có tiêu chí mức 1 ở A, C, D hoặc J.
- **Đạt có điều kiện:** các trường hợp còn lại, kèm việc cần sửa.
