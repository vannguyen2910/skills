# Theme

`theme/theme.json` dùng cho mọi video. Thử đổi thì sửa `theme.draft.json` (cách làm ở SKILL.md).

| Trường | Đổi cái gì |
|---|---|
| `version` | `promote` tự tăng, không sửa tay |
| `fps` | Số khung hình mỗi giây của video xuất ra. Giữ 30 vì đoạn cắt cũng ở 30 |
| `colors.ink` | Chữ đậm, nền dải chú thích |
| `colors.indigo` | Quả cầu sáng, viền khung, nhãn gõ |
| `colors.lime` | Màu nhấn: con trỏ, nhãn, chữ tô, nền trang phần, viền khung mặt |
| `colors.soft`, `colors.lavender` | Chữ phụ trên nền tối, vòng trang trí |
| `colors.dark` | Nền cover và khung kết |
| `colors.sectionLight`, `colors.sectionMid` | Hai đầu chuyển màu của trang phần (đổi `lime` thì xem lại hai màu này) |
| `font` | Tên một Google Font, phải có subset cần dùng |
| `timing.intro`, `.section`, `.outro` | Số giây của cover, trang phần, khung kết |
| `cursorLabels.cover`, `.outro` | Chữ cạnh con trỏ |
| `face.corner`, `.size`, `.margin`, `.radius`, `.border` | Góc, cỡ, lề, độ bo và viền khung mặt |
| `music.volume` | Âm lượng nhạc nền, 0 là tắt |

Đổi bố cục, hiệu ứng, hình trang trí hay kiểu nhãn thì theme không đủ: sửa trong `engine/src/` (`cards.jsx` cho cover, trang phần, khung kết; `steps.jsx` cho đoạn video; `marks.jsx` cho nhãn và zoom). Sửa `engine/` ảnh hưởng mọi video và không có bản nháp riêng, nên xem `V preview` và thử một video trước khi render lại cả loạt.

Giai điệu nhạc nằm trong `scripts/music.py`.
