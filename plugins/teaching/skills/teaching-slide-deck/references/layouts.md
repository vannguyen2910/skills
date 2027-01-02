# Layout

Đọc mục của đúng loại slide đang làm. Slide mới luôn bắt đầu từ một khuôn có sẵn rồi chỉ đổi nội dung.

Thứ tự tìm khuôn:

1. `templates/` của skill này (divider, lộ trình tuần, công cụ, bước kèm ví dụ).
2. `project/templates/slide-deck/lesson-patterns/` trong Design System (đọc `README.md` ở đó): `method-what-why-when`, `cards-3-icons`, `cards-3-lineart`, `cards-3-numbered`, `steps-vertical`, `compare-2`, `code-and-list`. Mẫu đã có click reveal và kích thước pin đúng.
3. Bảng "Slide chuẩn trong các deck Lesson" trong cùng README, rồi đọc slide đó ở deck Lesson (`lesson-decks.md`) và chép cấu trúc. Báo Winnie để thêm mẫu mới vào Design System.

Làm theo slide thật đã đọc, không dựng lại theo trí nhớ. Nếu `templates/slide-deck/` và `slides/template.html` trong Design System khác nhau, báo Winnie thay vì tự chọn.

## Section divider (trang chương)

Khuôn: `templates/divider.html`. Mẫu thật: `divider-01` của deck Lesson 1, 3, 4, 5.

- Nền `#f5d028`, chữ căn trái ở phần trái, một ảnh thật chiếm cột phải full-height (`left:1198px; width:722px; height:1080px; object-fit:cover`). Mọi khối đều pin theo toạ độ trong khuôn.
- Số phần (01, 02…): font **Syne** 210px đậm 800, `line-height:1`, `letter-spacing:-8px`, màu `#1a1325`. Không dùng Be Vietnam Pro cho số. Phần phụ lục hay tổng hợp không đánh số thì bỏ khối số.
- Tiêu đề `h2` rộng 1040px, Be Vietnam Pro 88px đậm 600. Hai dòng: dòng một `#1a1325`, dòng hai bọc `<span>` màu `#4a24c4`. Một dòng thì cả dòng hoặc từ nhấn là `<span>` tím. Không dùng `#6b3fee` (không đủ tương phản trên vàng).
- Dòng phụ JetBrains Mono 24px, `#3d3552`, một câu ngắn, `top:654px`. Tiêu đề một dòng thì `top:552px`. Câu dài quá 62 ký tự thì `height:80px`. Không có dòng phụ thì bỏ khối.
- Ảnh: lấy từ Pexels, khổ dọc 1344x2160, cho thấy bức tranh chung của phần đó, không phải chi tiết chỉ liên quan xa. Tránh ảnh có logo hay tên app khác. Không dùng lại ảnh trong cùng khoá, trừ trang Appendix.
- Ghi nguồn `Photo: <tác giả>, Pexels` ở góc dưới trái. Ảnh tự dựng thì bỏ dòng này.
- Đưa Winnie danh sách ảnh (link, tác giả, dung lượng) và chờ duyệt rồi mới tải, upload vào deck, thay `ASSET-ID`.
- `deck.json` phải khai báo font `syne` trong `faces` (`src` trỏ `project/ds/<namespace>/fonts/Syne-VariableFont_wght.ttf`), nếu không số rơi về Arial.
- Divider nào cũng có speaker notes: nói phần này gồm gì và nối với phần trước.

## Danh sách số (slide quy trình)

Dùng cho PROCESS, "Cách làm", "Use case", NUMBERED có thứ tự khi không có ảnh hay ví dụ đi kèm. Mẫu: `how-audit.html` của deck Lesson 6.

- `<section>` là khung `display:grid; grid-template-columns:0.8fr 1fr; gap:96px; padding:96px`.
- Tiêu đề bên trái (rộng khoảng 527px, 64px). Bên phải là danh sách 01, 02… mỗi dòng cao đều, cách nhau bằng đường kẻ mảnh `#14121f26`, không dùng card.
- Số Be Vietnam Pro 48px đậm màu ink; chữ 32px đậm (28px khi có sáu dòng trở lên).

## Card bước line-art và ví dụ

Khuôn: `templates/steps-with-example.html`. Dùng khi slide có ba đến bốn bước (hoặc mức, theo thứ tự) và một thứ để xem ở bên phải. Mẫu thật trong deck Lesson 1.1: `invoke-skill`, `ex-slash`, `md-html-usecase`, `rules-how`, `skill-folder`, `find-skills`.

- Kicker và tiêu đề một dòng trên cùng (72px; dài thì 64px). `<section>` là flex cột, `gap:32px`, `padding:96px`.
- Trái: card pinned `left:96px; width:764px`, hình line-art bên trái, tên bước và mô tả bên phải, không đánh số. Mũi tên xuống `left:166px` giữa hai card. Mỗi card một click, mũi tên hiện cùng card bên dưới.
- Ba card: `top 296/486/676`, cao 154, hình 132x92, tên 34px (dài thì 30 đến 32px để giữ một dòng).
- Bốn card: `top 336/492/648/804`, cao 128, hình 120x84, tên 30px, mũi tên cao 28.
- Phải: `left:924px; width:900px`, `top` bằng card đầu. Chọn một: ảnh thật (viền `#ddd7e6`, chú thích bên dưới), khung ví dụ chữ hoặc code (viền 2px ink), hoặc sơ đồ line-art tự vẽ khi chưa có ảnh (nói cho Winnie biết là hình vẽ). Ảnh bị cắt thì chỉnh `width` và `left` theo tỉ lệ ảnh.
- Câu chốt, nếu có, nằm dưới cột trái hoặc dưới khung phải, một dòng 24px.

## Prompt mẫu (ô chat)

Prompt trên slide luôn vẽ thành ô chat, không dùng khung viền ink, khung code tối hay nhãn “Prompt example”. Mẫu thật: `two-prompts`, `feed-build` của Lesson 5; `persona-howto`, `journey-howto` của Lesson 3.

- Chữ prompt 28px Inter `#1a1325`, không in đậm. Giữ khoảng 60 chữ; bản đầy đủ để trong notes hoặc file của lesson.
- Kết quả chạy thử (nếu có) là một dòng 24px nằm dưới ô chat. Prompt chưa chạy thì không ghi kết quả.
- Đặt cạnh card bước thì ô chat chiếm chỗ khung ví dụ bên phải (`top:296px; left:924px; width:900px; height:534px`). Vị trí và cỡ đổi theo slide, kiểu ô giữ nguyên.

```html
<div style="box-sizing:border-box; position:absolute; top:296px; left:924px; width:900px; height:534px; display:flex; flex-direction:column; justify-content:space-between; gap:16px; padding:40px 32px 24px; background:#ffffff; border:2px solid #e3e0e8; border-radius:36px; box-shadow:0 10px 30px rgba(26,19,37,0.10)">
  <div style="display:flex; flex-direction:column; padding:0 24px"><p style="font-family:Inter, Arial, sans-serif; font-size:28px; line-height:1.5; color:#1a1325">Prompt</p></div>
  <div style="display:flex; justify-content:space-between; align-items:center"><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Add" viewBox="0 0 24 24" fill="none" stroke="#6f6a7a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="width:36px; height:36px; flex:none"><path d="M12 4v16M4 12h16"/></svg><div style="display:flex; gap:24px"><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Send" viewBox="0 0 24 24" fill="none" stroke="#6f6a7a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="width:36px; height:36px; flex:none"><path d="M20 5v6a3 3 0 0 1-3 3H5M10 9l-5 5 5 5"/></svg><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Voice input" viewBox="0 0 24 24" fill="none" stroke="#6f6a7a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="width:36px; height:36px; flex:none"><path d="M5 11a7 7 0 0 0 14 0M12 18v3M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3z"/></svg></div></div>
</div>
```

## Line-art feature card

Dùng cho ba đến bốn ý ngang hàng (bằng chứng, lý do, so sánh), mỗi ý một hình. Không dùng card chỉ có chữ. Mẫu: `lesson-patterns/cards-3-lineart.html`; ví dụ thật: `ai-diversity` của Lesson 4, `criteria.html`, `ex-audit-record.html`.

- Card: `display:flex; flex-direction:column; justify-content:space-between; gap:24px; flex:1; padding:36px`, nền trắng, viền 2px ink, bo 22px, hàng `align-items:stretch`.
- Vùng hình: `display:flex; flex-direction:column; align-items:center; justify-content:center; flex:1`, chứa SVG viewBox 200x140, nét 1.4, hiển thị `429x300` (cao 260 đến 300px), không nền riêng hay khung phụ.
- Khối chữ ở đáy: tiêu đề 40px đậm `#1a1325`, mô tả 28px `#3d3552`.
- **Không đánh số** khi các card ngang hàng. Chỉ thêm số (Be Vietnam Pro 44px, `#6b3fee`) khi card thật sự là các bước theo thứ tự; danh sách dọc cũng vậy.
- Tiêu đề giữ một dòng (rút ngắn chữ nếu cần), mô tả có `min-height` đủ cho dòng dài nhất (ví dụ 78px cho hai dòng 28px).

## Lộ trình tuần (agenda mỗi tuần một slide)

Khuôn: `templates/week.html`. Mẫu thật: `week-1.html` đến `week-6.html` của deck Lesson 0. Nội dung bullet viết theo `writing.md`, mục "Agenda tuần".

- `<section>`: `display:flex; flex-direction:column; justify-content:center; gap:24px; padding:96px; background:#ffffff`.
- Cột trái: kicker “Tuần N” (JetBrains Mono 24px, `#1a1325`); `h2` rộng 720px, 72px, hai dòng, dòng hai `#6b3fee`; line-art riêng theo nội dung tuần (nét 1.4, `#1a1325`, hiển thị 400x280).
- Cột phải: bốn dòng pinned `left:917px; width:907px; height:192px; top:156/348/540/732`, `rise 1` đến `rise 4`. Mỗi dòng gồm dấu tích SVG 40x40 (nét 3.5, `#6b3fee`) và chữ Inter 32px rộng 830px, `gap:32px`. Ba dòng đầu có `border-bottom:1px solid #14121f26`.
- Không thêm nhãn “Bạn sẽ học” phía trên danh sách.
- Cả chuỗi giữ nền trắng. Sửa nội dung slide đã có thì giữ nguyên tên tuần và layout, trừ khi Winnie yêu cầu đổi.

## Công cụ (ba card có logo)

Khuôn: `templates/tools.html`. Mẫu thật: `tools.html` của deck Lesson 0 (nền đen).

- Ba card trắng pinned `left 96/680/1264; top 300; width 560; height 600`, mỗi card một click. Vùng logo `flex:1` căn giữa; đáy là tên nhóm 40px và một câu 28px `#3d3552` có `min-height:84px`.
- Một card cho một nhóm công cụ. Một logo thì 180x180; nhiều logo xếp một hàng, khoảng 112x112, `gap:48px`; tăng cỡ logo nào có viền trống trong file cho cân mắt.
- **Logo lấy từ file thật, không tự vẽ.** Tìm trong repo trước. Phải tải về thì hỏi Winnie trước (tên file, nguồn, dung lượng). Mở SVG kiểm không có script hay link ngoài, lưu vào `assets/logos/` của lesson kèm `SOURCES.md` (nguồn, ngày, giấy phép; chưa kiểm thì ghi `[to confirm]`), rồi upload làm asset của deck.
- Mô tả viết chung chung: công cụ dùng để làm gì trong khoá. Không nêu tính năng cụ thể hay thứ phụ thuộc gói tài khoản, vì học viên có thể dùng tài khoản miễn phí.
- Tên công cụ AI chỉ nêu trên slide này khi Winnie yêu cầu. File lesson vẫn dùng "công cụ AI".

## Slide định nghĩa: What/Why/When (layout Method)

**Mọi slide "X là gì?" / "What is X?" dùng mẫu này**, kể cả khái niệm có công thức riêng (công thức làm tiêu đề cột WHAT). Không dùng ba card to, không để mỗi cột chỉ một câu. Winnie duyệt mẫu ngày 2026-12-15 (Lesson 5 `opp-what`); ví dụ thật cùng deck: `journey-what`, `persona-what`, `problem-what`, `dc-what`, `syn-statement`. Mẫu này thay kiểu đoạn văn cũ (cột từ `top 520`) trong `lesson-patterns/method-what-why-when.html` và thay kiểu "bullet trái, hình phải" của Lesson 5.

- Section: padding 96px, nền trắng.
- Hàng đầu: trái là kicker ("Định nghĩa" / "Definition") và tiêu đề 72px, tên khái niệm màu `#6b3fee`; phải là khung icon 460x230, viền 5px ink, bo 20px.
- Ba cột: viền trên 4px ink, `left 96/696/1296`, `top 360`, `width 528`, cao 600, `padding-top` 28px, `gap` 20px; mỗi cột hiện theo một click.
- Trong mỗi cột: nhãn WHAT, WHY, WHEN (JetBrains Mono 24px, `#4a24c4`); câu chính Be Vietnam Pro 34px đậm 600, `min-height` 90px; rồi **ba dòng** Inter 28px `#3d3552`, mỗi dòng `padding-top` 18px và đường kẻ trên 2px `#14121f26`. Không chấm tròn đầu dòng.
- Mỗi dòng tối đa hai hàng chữ. Một trong ba dòng nên là ví dụ từ case của lớp (`e.g. ...`). Nội dung thêm vào phải lấy từ notes hoặc lesson, không bịa.
- Icon line-art theo nội dung slide: hiển thị `240x168`, nét `#1a1325` dày 1.7. Icon lưới 8 ô của template chỉ dành cho Crazy 8s.
- Kiểu thẻ What/Why/Ẩn dụ (`github-what`, `md-file`) là layout khác, để nguyên.

## Slide ví dụ ảnh tràn

Dùng cho ảnh chụp sản phẩm hoặc bảng làm việc thật (trang hub, bảng feedback, trang finding) khi cần cả lớp đọc ảnh.

- Section nền trắng, một `<img>` `position:absolute; left:0; top:0; width:1920px; height:1080px; object-fit:contain`. Không kicker, không tiêu đề, không chữ trên slide, không click-reveal.
- `alt` mô tả đủ để người không thấy ảnh hiểu: ảnh là gì, có những vùng nào.
- Ảnh thật chứa tên hoặc email người dùng: hỏi Winnie có che không trước khi đưa lên deck.
- Notes theo thứ tự: slide này là gì và nối với slide trước thế nào (không mở bằng "Slide trước nói"), đọc ảnh theo từng vùng, ý nghề rút ra, rồi một câu hỏi cho lớp có dấu hỏi.
- Lưu ảnh vào `lessons/<NN>-<slug>/assets/` và tải lên deck cùng tên.

## Bìa

- Nhãn trên bìa là giai đoạn design process (Discover, Define, Develop, Deliver), lấy từ thư mục của lesson (`01-discover` đến `04-deliver`). Không dùng "Day N" hay "Sau bài X".
- Bên phải chỉ có ảnh. Không chồng tên giảng viên hay lớp phủ màu; tên đã nằm ở dòng năm bên trái.
- Ảnh từ nguồn miễn phí (Pexels, Unsplash), kiểm giấy phép trên trang ảnh. Không dùng ảnh có logo, thương hiệu hoặc tên riêng thật trên màn hình. Cần ảnh có màn hình của bài: lấy ảnh điện thoại màn hình trống rồi ghép màn hình của bài. Lưu ảnh gốc, bản ghép và giấy phép vào `assets/` của lesson (ghi trong `SOURCES.md`), upload bản cuối làm asset.
