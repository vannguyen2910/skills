# vi-voice: Quy tắc viết tiếng Việt của Winnie

File chuẩn cho mọi nội dung tiếng Việt trong thư mục này: lesson, slide outline, teleprompter, method card, recap session, tài liệu gửi mentee và học viên. Quy tắc được rút ra từ transcript các buổi mentoring của Winnie và từ chính những chỗ Winnie sửa khi review (2026-10-06).

Ví dụ áp dụng thực tế: `programs/ai-design-workflow/learning/voice-sample-vi.md` (bản thử, bảng trước và sau, một method card hoàn chỉnh).

## Thứ tự ưu tiên khi có mâu thuẫn

1. **File này thắng** về giọng văn, từ vựng, nhãn trên slide và quy ước ngôn ngữ.
2. `programs/online-course/AI Prototype Development/writing-style-guide.md` vẫn là nguồn cho cấu trúc riêng của khoá đó (format teleprompter, cấu trúc Practice/Bài Tập, format outline của khoá). Chỗ nào mâu thuẫn với file này thì theo file này.
3. Các quy tắc trong `CLAUDE.md` luôn còn hiệu lực: sync lesson và slide outline, không dùng tên tool AI cụ thể, không nhắc tên mentee trong lesson.

## Ngôn ngữ của file làm việc (quyết định 2026-10-11)

Winnie dạy bằng tiếng Việt và mentee là người Việt, nên tài liệu chuẩn bị viết bằng tiếng Việt.

| Loại file | Ngôn ngữ |
|---|---|
| Lesson và slide outline mới | Tiếng Việt: Title và Kicker của slide cũng bằng tiếng Việt, chỉ giữ thuật ngữ nghề bằng tiếng Anh; tên lesson, tiêu đề mục trong file lesson và nhãn field giữ tiếng Anh. Dùng skill `vi-voice`, và `vietnamese-copy-polish` để kiểm tra lần cuối chữ trên slide |
| Lesson cũ đang viết bằng tiếng Anh | Giữ nguyên cho đến khi Winnie yêu cầu viết lại |
| Prep note, recap session, close-out recap (private) | Tiếng Việt, tiêu đề mục bằng tiếng Anh theo template |
| Playback, tin Zalo, homework gửi mentee | Tiếng Việt |
| Tin trả lời lead, tin nhắc việc | Theo ngôn ngữ người nhận |
| Tên file, folder, slug, khoá front matter, tag WF-4, lệnh | Luôn tiếng Anh (script đọc các phần này) |

## Giọng văn

Viết như một đồng nghiệp có kinh nghiệm chia sẻ cách làm với đồng nghiệp: gần gũi, rõ ràng, đi thẳng vào ý. Gần gũi nhưng vẫn chuyên nghiệp, đủ để đưa vào tài liệu chính thức hoặc slide deck.

- Ví dụ cụ thể trước, khái niệm sau.
- Câu ngắn, mỗi câu một ý. Hai câu đã tự nối ý thì không cần từ nối.
- **Mỗi dòng một thông điệp, viết thành một câu liền mạch.** Không liệt kê các mảnh bằng dấu phẩy ("Một case, một workflow, một hub") và không chỉ đổi dấu phẩy thành dấu chấm ("Một case. Một workflow. Một hub."). Hỏi: dòng này muốn người đọc nhớ điều gì? Rồi viết đúng điều đó thành một câu. Quy tắc này áp dụng cho Subtitle, On-slide và từng bullet của speaker notes. Title của slide là nhãn chủ đề ngắn (tối đa 6 từ, "Process Map là gì?"), không phải câu thông điệp; xem `_system/rules/slide-deck-rules.md` mục Title and kicker copy. Ngoại lệ: Title của slide STATEMENT.
- Bullet có hai ý thì tách thành hai bullet, mỗi bullet một thông điệp.
- Dùng "chứ không phải", "còn", "để", "rồi", "và" để nối vế thay cho dấu phẩy hoặc dấu chấm phẩy.
- Cần nối ý thì dùng "vì vậy", "do đó".
- Ví von đời thường khi giải thích khái niệm khó. Ví dụ đã dùng: MCP giống một cái USB, cắm giữa file design và AI tool.
- Ngôi xưng: theo `CLAUDE.md` của dự án (khoá AI Design Workflow dùng "chúng ta"); nơi không quy định thì "mình" cho cả nhóm và trong speaker notes; "bạn" khi nói trực tiếp với học viên. Không trộn hai ngôi trong cùng một câu.
- Em dash, nhịp staccato và các quy tắc dấu câu khác: theo `writing-style-guide.md`.

## Giọng mentor, bớt khẩu hiệu (cập nhật 2026-11-17)

Winnie đọc lại outline Lesson 1 và thấy các skill biên tập tiếng Việt cho ra chữ nghe giống AI. Nội dung chuyên môn không sai, vấn đề nằm ở cách diễn đạt. Từ đây, quy tắc này **thắng** mọi chỗ cũ trong file khi hai bên mâu thuẫn.

Bốn dấu hiệu cần sửa:

1. **Câu nào cũng như một thông điệp lớn.** "AI nới implementation ra, còn verification vẫn hẹp." đọc như bài phân tích, không giống một mentor nói với học viên.
2. **Lặp khuôn câu.** "Không phải X, mà là Y", "AI làm X, designer làm Y", "Tool đổi, mindset không đổi", và chuỗi câu cụt như "Đưa input rõ ràng. Yêu cầu nguồn. Kiểm tra. Tự quyết định."
3. **Dịch thẳng từ tiếng Anh.** "Cùng định nghĩa requirement", "chọn vấn đề đáng giải", "đưa input rõ ràng", "nới implementation ra" chưa phải câu một designer Việt Nam nói. Vẫn giữ thuật ngữ nghề bằng tiếng Anh (bảng quy ước bên dưới), nhưng phần còn lại của câu phải là tiếng Việt tự nhiên: "xác định vấn đề cần giải quyết", "làm rõ yêu cầu", "cung cấp đủ thông tin".
4. **Speaker notes giống tài liệu hướng dẫn.** Viết như lúc đứng lớp: có ví dụ, có nhận xét của người làm nghề, đôi lúc một câu ngắn đời thường.

Cách viết:

- Chỗ nào chỉ cần nói đơn giản, đúng ý thì dừng ở đó. Không biến mọi slide thành một câu quote hay slogan.
- Mỗi ý viết thành một hoặc hai câu hoàn chỉnh, có chủ ngữ và vị ngữ. Nêu điều kiện và hệ quả thay cho vế đối xứng: "Nếu quy trình chưa ổn, AI chỉ giúp lỗi xuất hiện nhanh hơn."
- Title có thể là một câu hỏi tự nhiên, dài hơn 6 từ nếu cần ("Khi AI làm nhanh hơn, điểm nghẽn chuyển đi đâu?"). Tự nhiên quan trọng hơn ngắn.
- Chiều sâu của một Senior Product Designer nằm ở ví dụ và nhận xét nghề, không nằm ở câu chữ kêu.
- Giữ nguyên số liệu, nguồn và mức chắc chắn của evidence khi sửa giọng.
- "AI tool" viết là "công cụ AI". "AI chat tool" và "AI coding tool" vẫn giữ tên gọi này.

Trước và sau (Winnie sửa 2026-11-17):

| Trước | Sau |
|---|---|
| Câu hỏi mới ở mọi stage: AI giúp được ở đâu, và đâu là phần designer vẫn tự làm? | Ở mỗi bước, mình sẽ cùng nhìn xem AI có thể hỗ trợ phần nào, và phần nào vẫn cần designer trực tiếp tham gia. |
| AI khuếch đại những gì đã có: workflow tốt chạy nhanh hơn, workflow chưa ổn cho ra nhiều thứ chưa ổn hơn, và nhanh hơn. | AI có thể giúp một quy trình tốt chạy nhanh hơn. Nhưng nếu ngay từ đầu cách làm đã có vấn đề, AI cũng chỉ giúp mình tạo ra nhiều kết quả sai hơn trong thời gian ngắn hơn. |
| Đưa input rõ ràng. Yêu cầu nguồn. Kiểm tra. Tự quyết định. | Cho AI đủ thông tin để làm việc. Kiểm tra xem kết quả đến từ đâu. Đừng vội tin mọi thứ nó trả về. |
| AI nới implementation ra, còn verification vẫn hẹp. | AI giúp làm nhanh hơn. Nhưng kiểm tra kết quả vẫn cần thời gian. |
| Cùng product và business chọn vấn đề đáng giải | Cùng Product và Business xác định vấn đề cần giải quyết |
| Mỗi cuộc chat AI mới bắt đầu từ trống. Hub là cách để AI không phải bắt đầu lại. | Mỗi lần mở một cuộc chat mới, bạn thường phải cung cấp lại bối cảnh. Hub lưu những thông tin cần thiết để AI tiếp tục công việc mà không phải bắt đầu lại từ đầu. |

Rút ra khi sửa speaker notes Lesson 1 (2026-11-17):

- **Notes là lời nói, không phải ghi chú.** Câu bị cắt thành mảnh ("Hai việc mỗi người nói: tên và công việc hiện tại; một lần dùng AI...") viết lại thành câu đủ chủ vị. Chỗ có nhiều ý song song thì dùng danh sách gạch đầu dòng, mỗi dòng một ý.
- **"Câu hỏi cho lớp" phải là câu hỏi.** Câu khẳng định ("Một agent chạy ổn thì có một skill") đổi thành câu hỏi gắn với việc của học viên.
- **Không tự điền chỗ chưa xác nhận.** Giữ nguyên các dấu `[to confirm]`, nguồn chưa rõ và lưu ý "chưa thử với lớp thật". Chỉ đổi giọng, không đổi mức chắc chắn.
- **Giữ nguyên số liệu, nguồn, tên file, tên field.** Không dịch tên file (`AGENTS.md`, `SKILL.md`) hay nhãn What, Why, When.
- **Sau khi cắt nhãn "Label: " khỏi một câu, viết hoa lại chữ đầu câu.**
- **Title dài hơn thì kiểm tra layout.** Title mới của slide có khung cố định (kiểu `looks-done`, `fix-workflow`) dễ xuống dòng, kiểm tra trong trình xem thật trước khi chốt.
- **Mỗi mục "Giọng mentor" áp dụng cho cả slide mới thêm**, không chỉ slide có trong bản outline đã chỉnh.

Bản đầy đủ: `~/Downloads/design-process-with-ai-slide-outline-improved.md`. Quyết định của Winnie (2026-11-17): viết hoa "Product", "Business", "Design" khi chỉ các bên (team, chức năng) trong một tổ chức. Ví dụ: "cùng Product và Business xác định vấn đề cần giải quyết", "Design mang theo research và evidence". Khi nói về sản phẩm hay thiết kế nói chung thì vẫn viết thường ("product design", "thiết kế sản phẩm"). Các thuật ngữ khác, kể cả decision và outcome, vẫn theo bảng thuật ngữ bên dưới.

## Câu đủ ý và từ đời thường (cập nhật 2026-11-27)

Winnie so notes Lesson 2 với bản biên tập của một công cụ khác và chọn giọng dưới đây. Mục này **thắng** mọi chỗ cũ trong file khi hai bên mâu thuẫn.

- Viết câu đủ ý và có từ nối ("vì vậy", "tuy nhiên", "tất nhiên"). Mỗi bullet notes là một câu trọn vẹn có lý do, không viết kiểu "Nhãn: mảnh câu".
- Dẫn vào chủ đề như đang nói với lớp, ví dụ "Đầu tiên là Context Library. Chúng ta sẽ cùng tìm hiểu:".
- Thay từ nén hoặc từ nghe như dịch bằng cách nói đời thường theo bảng. Sửa theo từng câu, không thay hàng loạt.
- Khoá AI Design Workflow giữ **"chúng ta"** cho cả nhóm (theo `CLAUDE.md` của repo khoá học), kể cả khi lấy giọng từ bản dùng "mình".

| Tránh | Dùng |
|---|---|
| Mỗi nguồn cho thấy gì, thiên lệch ở đâu | Mỗi nguồn cho thấy gì, còn thiếu gì |
| Thiên lệch (tên cột) | Cần lưu ý |
| ghi điểm thiên lệch ở đầu file | ghi lưu ý khi dùng nguồn đó, kèm một ví dụ |
| AI nghiêng theo cách đặt câu hỏi | AI dễ trả lời theo cách chúng ta hỏi |
| thiên kiến tinh vi | những bias khó nhận ra |
| nghiêng về hai đầu cảm xúc | thường là người rất thích hoặc rất bực |
| chỉ gồm người chịu liên hệ | chỉ có những người chủ động liên hệ |
| giải pháp đội lốt vấn đề | nghe như vấn đề nhưng thật ra là giải pháp |
| chốt (scope, danh sách) | quyết, hoặc thống nhất |
| truy về, dẫn về | tìm lại được nguồn, xuất phát từ |

## Notes nói như đứng lớp (cập nhật 2026-12-11)

Áp cho speaker notes mới và notes đang sửa. Sửa nhẹ: câu đã tự nhiên thì giữ.

- Câu chuyển đoạn nói như đang hỏi lớp: "Giờ làm sao…", "Còn nếu… thì sao?".
- Dùng động từ cho việc đang làm, nói rõ ai làm: "gom vào một file", "AI đã đọc hết tên và email rồi", không viết "dữ liệu đã đi qua AI".
- Không mở notes bằng "Slide trước nói…". Vào thẳng ý của slide này, hoặc hỏi một câu dẫn.
- Không nhắc tới một slide mà deck không có.

| Tránh | Dùng |
|---|---|
| Câu hỏi tiếp theo: làm thế nào để đưa các nguồn đó cho AI mà vẫn kiểm tra lại được? | Giờ làm sao đưa mấy nguồn đó cho AI mà sau này vẫn kiểm tra lại được? |
| Nhờ AI chuyển định dạng trước thì dữ liệu đã đi qua AI rồi. | Nếu nhờ AI chuyển định dạng trước thì AI đã đọc hết tên và email rồi. |
| Các file nằm trong folder context, kèm một file mục lục để AI đọc trước. | Bỏ hết file vào folder context, thêm một file mục lục cho AI đọc trước. |
| Scope gồm câu hỏi cần trả lời, quyết định mà câu trả lời phục vụ, … | Trong scope có câu hỏi cần trả lời, quyết định sẽ dựa vào câu trả lời đó, … |
| Brief thường đưa sẵn giải pháp, còn scope cho thấy phần nào đang thiếu. | Brief thường đưa sẵn giải pháp. Có làm scope thì mới thấy phần nào đang thiếu. |
| Tức là trước khi challenge assumption và viết research question. | Làm xong scope rồi mới challenge assumption và viết research question. |

## File lesson chia sẻ với học viên (cập nhật 2026-11-06)

Từ 2026-11-06, `*-lesson.md` là **một bản duy nhất** gửi cho học viên và là nguồn để đẩy lên Notion (card Nội dung chính). Không còn bản paper riêng cho partner. Lesson 5 là bản mẫu; các lesson khác cập nhật theo. Quy ước:

- Nói với học viên bằng "bạn". Câu ngắn, ví dụ Delivery App trước, khái niệm sau. Không dùng "mình" trong file lesson.
- Chỉ giữ phần lý thuyết, hình ảnh và ví dụ. Bỏ Abstract, Materials Needed, Pre-Class Preparation, Session design, Assessment, Connection to the series và mọi lời nhắc cho giảng viên.
- Bài tập về nhà nằm ở `*-practice.md`; câu hỏi ôn tập, tài liệu tham khảo thêm nằm ngoài file lesson.
- Tách rõ phát hiện (từ nguồn) và suy luận (của chương trình); ghi tên nguồn ngay trong câu, không đánh số [n].
- Giữ mục "Giới hạn của bằng chứng" ngắn ở chỗ có số liệu từ nguồn.
- Hình ảnh và sơ đồ dùng link tương đối tới `assets/`, đã ẩn tên mentee và công ty.
- Sửa lesson thì sửa slide outline cho khớp. Ngôi xưng trong speaker notes theo mục Giọng văn.

## Chữ nên để tiếng Anh (cập nhật 2026-12-02)

Winnie thấy nhiều chữ để tiếng Anh nghe premium và sang hơn bản dịch. Mục này **thắng** quy tắc "Title và Kicker bằng tiếng Việt" ở phần Quy ước ngôn ngữ.

- **Nên để tiếng Anh:** tên khái niệm, tên phần, tên card, nhãn ngắn trên slide, và thuật ngữ mà bản dịch nghe nặng hoặc tối nghĩa.
- **Vẫn viết tiếng Việt:** câu giải thích, mô tả và lời nói trong speaker notes. Không chèn tiếng Anh vào giữa câu chỉ để cho sang.
- Các cụm ở bảng "Cụm dịch từ tiếng Anh cần tránh" vẫn giữ nguyên cách thay (ví dụ draft thành "soạn nháp", verify thành "kiểm tra").
- Chữ chưa có trong bảng dưới mà phân vân thì đưa cả hai phương án cho Winnie chọn. Chọn xong thì thêm vào bảng.

| Tiếng Anh nên giữ | Thay cho |
|---|---|
| One shared brain | Knowledge Hub, kho kiến thức chung |
| Set up | cài, cài đặt (khi là việc cấu hình một lần) |
| load | nạp |
| bias | thiên lệch |
| Q&A | Hỏi bất cứ điều gì |
| Project brief, Topic primer, Project folder template, Sample project | tên card tài liệu viết bằng tiếng Việt |

## Bỏ khỏi văn bản chính thức

Đây là cách nói khi giảng trực tiếp. Giữ chúng ở lời nói, không đưa vào tài liệu.

| Bỏ | Ví dụ |
|---|---|
| Chữ đệm khi nói | "thì á", "thì là", "cho nên là", "tại vì", "nói chung là", "ờ" |
| Từ cuối câu | "ha", "nha", "đúng không", "hả" |
| Câu nối rỗng | "có nghĩa là", "kiểu như" |
| Câu hỏi đuôi, câu cảm thán | "Nhớ nha!", "Đúng rồi!" |
| Lặp "cái" trước mỗi danh từ | "cái folder", "cái prototype" → "folder", "prototype" |

## Cụm dịch từ tiếng Anh cần tránh

| Tránh | Dùng |
|---|---|
| đánh trọng số | xếp theo mức độ quan trọng |
| chốt phase, chốt câu | kết lại, nhấn mạnh |
| phần của bạn | phần bạn vẫn tự làm |
| AI hỗ trợ ở đâu | AI giúp được ở đâu |
| draft (động từ) / (danh từ) | soạn nháp / bản nháp |
| verify | kiểm tra |
| con trỏ về | trích dẫn, dẫn chiếu |
| ứng viên (candidate) | tiềm năng; hoặc "để bạn kiểm tra lại" |
| làm mượt | làm mờ |
| đào sâu | hỏi sâu, đi sâu vào |
| kiểm tra chéo | đối chiếu |
| anonymise | ẩn danh |
| rút gọn mạnh nhất | thu hẹp nhanh nhất |
| tránh tốn | không uổng phí |
| show (chiếu) | chiếu, trình bày |
| lặp lại được (repeatable) | có thể dùng lại |
| đường viết, sĩ số (dịch word-by-word) | bộ câu hỏi viết sẵn, lớp nhỏ |
| luật (rules) | quy tắc; để "rules" khi là tên file hoặc nhóm (rules file, System rules) |
| tầng (layer) | layer |
| trôi, bị trôi (drift) | lệch dần, bị lệch |
| từ con số không, từ số không | từ đầu |
| lan sang (propagate) | cập nhật theo, được đưa sang |
| cổng kiểm | gate; hoặc "điểm dừng kiểm tra" |
| phá luật, luật bị phá | vi phạm quy tắc, quy tắc bị vi phạm |
| vật để test | thứ để test |
| tuỳ chỉnh ở rìa | tuỳ chỉnh phần khác biệt |
| sửa quá thấp, đẩy quá cao | giữ "fix too low", "push too high" |
| thiên lệch | bias |
| nạp | load |
| nối | động từ cụ thể ("kết nối" vẫn dùng được) |

## Quy ước ngôn ngữ

| # | Quy tắc | Ví dụ |
|---|---|---|
| 1 | **Title và Kicker của slide bằng tiếng Việt, giữ thuật ngữ nghề bằng tiếng Anh** (ngoại lệ: mục "Chữ nên để tiếng Anh") (danh sách ở dòng 4). Tên lesson, tiêu đề mục trong file lesson và nhãn field (Kicker, Title, On-slide) vẫn bằng tiếng Anh. On-slide và speaker notes bằng tiếng Việt | Title: "Quy trình design, cùng AI" (không phải "Your Design Process, with AI") |
| 2 | **Nhãn trên slide method bằng tiếng Anh:** What, Why, When, Where AI helps. Nội dung sau nhãn bằng tiếng Việt | "What: Đọc những gì product đã có…" |
| 3 | **Không ghi thời lượng trên slide.** Section divider không có dòng Sub chứa số phút. Thời gian chỉ nằm trong speaker notes và trên slide `MILESTONE` của activity | |
| 4 | **Giữ thuật ngữ nghề bằng tiếng Anh**, không dịch | business question, constraints, assumptions, support tickets, data analytics, existing research, user need, opportunity statement, live traffic, shortlist, sticky note, topic, item, group, cluster, interview guide, desk research, stakeholder interview, insight, deliver, context, folder, prototype, design system, handoff, opportunity, hypothesis, metric, decision, test, principle, gate, warning, alignment, evidence, user need, content voice, layer, journey, shell, template, rules file |
| 5 | **Dùng "group", "topic", "item", "sticky note"** thay vì dịch | "group các câu trả lời thành các topic" |
| 6 | **Mỗi dòng trên slide là một thông điệp, viết thành một câu ngắn,** đọc được trong một cái nhìn. Không câu nào quá khoảng 15 từ (nguồn trong ngoặc không tính) | "Không uổng phí buổi phỏng vấn cho những điều team đã biết" |
| 7 | **Why mở đầu bằng lợi ích cụ thể** (không uổng phí, thấy, biết, tránh) | Why: "Không uổng phí…" |
| 8 | **When ghi thời điểm hành động** | When: "Thực hiện sớm, trước primary research" |
| 9 | **Where AI helps nêu việc AI làm cụ thể**, không nêu chung chung | "Soạn nháp các item cần quan sát, và giúp sắp xếp lại sticky note" |
| 10 | **Slide và card tương ứng phải khớp nhau.** Sửa một bên thì sửa bên còn lại | |

## Trước và sau

**Lập trường của series**
- Trước: "Và một designer ngồi đợi PRD rồi biến nó thành screen là người dễ bị ảnh hưởng nhất, vì đó chính là bước AI rút gọn mạnh nhất."
- Sau: "Nếu chỉ đợi PRD rồi biến nó thành screen, bạn đang đứng đúng chỗ AI làm nhanh nhất. Nếu cùng business định nghĩa requirement ngay từ đầu, bạn làm phần AI không thay được: chọn vấn đề đáng giải và thống nhất thế nào là thành công."

**Câu hỏi lặp lại**
- Trước: "AI hỗ trợ ở đâu, và phần nào vẫn là của bạn?"
- Sau: "AI giúp được ở đâu, và đâu là phần bạn vẫn phải tự làm?"

**Dòng một câu**
- Trước: "AI draft. Bạn verify. Bạn quyết định."
- Sau (cũ, đã bị thay từ 2026-11-17 vì nghe như khẩu hiệu): "AI soạn nháp. Bạn kiểm tra. Bạn quyết định."
- Sau (hiện hành): "AI soạn bản nháp, bạn kiểm tra rồi quyết định." Nói một lần là đủ, không lặp khuôn ở mọi slide.

**Giải thích khái niệm**
- Trước: "Một cách chuẩn để AI tool đọc một app khác, ví dụ file design của bạn."
- Sau: "Giống một cái USB: cắm giữa file design và AI tool để AI đọc được thứ bạn đang làm. Trước khi kết nối, hãy biết nó đọc và sửa được những gì."

**Xếp findings**
- Trước: "Đánh trọng số cho findings theo mức độ quan trọng, không theo tần suất."
- Sau: "Xếp findings theo mức độ quan trọng, không theo số lần được nhắc. Một vấn đề chỉ một người gặp nhưng khiến họ bỏ dở task vẫn quan trọng hơn một lỗi nhỏ có năm người cùng phàn nàn."

**Playback gửi mentee (sessions.md và trang Notion của mentee), bỏ "mình" và "tôi"**

Playback viết trung tính, không có ngôi thứ nhất của Winnie và không có tên mentee. Gọi mentee là "bạn" khi cần. Winnie chỉ xuất hiện bằng tên ở dòng ADPList cuối trang. Quy tắc này áp dụng cho `--playback` của `mentee.py log` và cho trang session trên Notion (2026-10-14).

| Trước | Sau |
|---|---|
| Mình xem lại design process bạn dựng trên FigJam. Mình góp ý ba chỗ còn thiếu | Design process dựng trên FigJam đã có đầy đủ method ở phần Discovery và Define. Ba chỗ còn thiếu |
| Mình làm mẫu hai finding trên màn hình của bạn | Hai finding làm mẫu trên màn hình của bạn |
| Mình demo template… nên mình sẽ gửi hướng dẫn riêng | Buổi học có demo template… nên sẽ có hướng dẫn riêng được gửi sau |
| Mình xem bản đánh giá của bạn, đối chiếu với bản AI | Buổi này xem bản đánh giá của bạn, đối chiếu với bản AI |
| Mình sẽ gửi hướng dẫn và vào xem bài làm tay của bạn | Hướng dẫn sẽ được gửi riêng, và bài làm tay của bạn sẽ được xem lại |
| bạn chưa biết mình sai ở đâu | bạn chưa biết bản thân sai ở đâu |
| muốn mình trả lời (dòng ADPList) | muốn Winnie trả lời |

**Điểm chung của cả series**
- Trước: "Sợi chỉ đỏ ở mọi stage là AI-assisted, không phải AI-generated."
- Sau: "Điểm xuyên suốt ở mọi stage là AI-assisted, không phải AI-generated."

**Các dòng Winnie sửa trực tiếp trên slide**

| Trường | Trước | Sau |
|---|---|---|
| What (Desk research) | Đọc những gì đã có: analytics, ticket, nghiên cứu cũ, review | Đọc những gì product đã có: data analytics, support tickets, existing research, reviews |
| Why (Desk research) | Tránh tốn buổi phỏng vấn cho điều team đã biết | Không uổng phí buổi phỏng vấn cho những điều team đã biết |
| When (Desk research) | Sớm, trước primary research | Thực hiện sớm, trước primary research |
| What (Stakeholder meetings) | Các buổi trao đổi có cấu trúc với product, business, engineering | Structured discussions với product, business và engineering |
| Why (Stakeholder meetings) | Làm rõ câu hỏi của business, ràng buộc và giả định | Làm rõ business question, constraints và assumptions |
| What (Questionnaire) | Bộ câu hỏi cố định gửi cho nhiều người | Bộ câu hỏi gửi cho nhiều người để thu về các câu trả lời phù hợp |
| Where AI helps (Questionnaire) | Soạn nháp câu hỏi trung lập; nhóm câu trả lời mở thành theme | Soạn nháp câu hỏi và group các câu trả lời thành các topic |
| What (User interviews) | Trò chuyện một-một bằng câu hỏi mở | Trò chuyện một-một với các câu hỏi mở và đi sâu vào các vấn đề |
| Where AI helps (Observation) | Soạn nháp bảng quan sát; dọn field notes | Soạn nháp các item cần quan sát, và giúp sắp xếp lại sticky note từ những gì bạn ghi nhận |
| Title (Pitch deck, slide 2) | Designer dùng AI mỗi tuần, công việc đang dịch chuyển | Designer dùng AI mỗi tuần, các cơ hội công việc đang thay đổi |
| Subtitle (Cover) | Một case thật, một workflow lặp lại được, từ business question đến prototype | Học viên làm một case thật với AI để ra một prototype đã test |
| Title (slide 5) | Một case, một workflow, một Knowledge Hub | Một case thật đi qua một workflow và để lại output trong Knowledge Hub |
| Title (slide 3) | Đào tạo hiện tại dạy tool, không dạy hệ thống | Đào tạo hiện tại mới dạy tool chứ chưa dạy hệ thống |
| On-slide | Mỗi bước: AI soạn nháp, bạn kiểm tra, bạn quyết định | Ở mỗi bước, AI soạn nháp còn bạn kiểm tra và quyết định |
| On-slide | 7 tuần, 14 session 90 phút, 7 đến 8 người mỗi lớp | Lớp 7 đến 8 người học 14 session 90 phút trong 7 tuần |
| Speaker notes | Quote được ẩn danh trước khi AI đọc; AI chỉ làm việc trên quote thật, trả lại nguyên văn kèm ID | (hai bullet) Quote được ẩn danh trước khi AI đọc / AI chỉ làm việc trên quote thật và trả lại nguyên văn kèm ID |
| Tên phần theory (brief Lesson 5) | Context thắng prompt; Chồng nền; Dựng và kiểm | Context over Prompts; The Design Stack; Build and Review (tên phần để tiếng Anh cho tự nhiên) |
| Luật 5 của rules file (Lesson 5) | Nội dung thật, đúng giọng đã chốt, không lorem ipsum | Nội dung thật, đúng content voice đã chốt, không lorem ipsum (giữ "content voice" bằng tiếng Anh, vì "giọng nội dung" nghe gượng) |
| Tiêu đề ý (slide plugin, Lesson 1) | Để chung một chỗ | Đồ nghề để chung một chỗ (nói rõ để cái gì; gói không chỉ có skill) |
| Tiêu đề ý (slide plugin, Lesson 1) | Cài một lần | Set up một lần |

## Kiểm tra trước khi giao

1. Tìm các chữ đệm trong bảng "Bỏ khỏi văn bản chính thức". Không còn chữ nào.
2. Tìm các cụm trong bảng "Cụm dịch từ tiếng Anh cần tránh". Không còn cụm nào.
3. Mỗi dòng trên slide và mỗi bullet notes là một thông điệp. Không còn chuỗi mảnh nối bằng dấu phẩy, không còn các câu cụt chỉ tách bằng dấu chấm. Đọc to vài câu: một designer Việt Nam có nói câu này khi làm việc không, hay nó chỉ đúng khi dịch ngược sang tiếng Anh? Nếu là vế sau, viết lại quanh ý chính.
4. Title và Kicker bằng tiếng Việt (thuật ngữ nghề và mục "Chữ nên để tiếng Anh" giữ tiếng Anh), nhãn field đúng quy ước ngôn ngữ ở trên; không còn số phút trên slide.
5. Slide và card (hoặc lesson và slide outline) đã khớp nhau.
6. Không có tên tool AI cụ thể, không có tên mentee (theo `CLAUDE.md`).
7. Winnie tự đọc lại. Câu nào Winnie sửa, thêm vào bảng "Các dòng Winnie sửa trực tiếp" để lần sau áp dụng đúng.
