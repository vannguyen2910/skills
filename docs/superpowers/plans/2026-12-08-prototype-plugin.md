# Plugin `prototype` Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (or superpowers:subagent-driven-development) to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax.

**Goal:** Gom các skill về prototype và design system vào một plugin `prototype`, và viết 6 skill còn lại.

**Architecture:** Claude Code chỉ đọc skill ở `plugins/<plugin>/skills/<name>/SKILL.md`, không đọc folder con lồng thêm. Vì vậy "một folder" ở đây là một plugin mới: `plugins/prototype/`. Sáu skill mới chỉ là hướng dẫn (một file `SKILL.md`), không thêm script.

**Tech Stack:** Markdown, Node, bash.

**Spec:** bảng 8 skill đã chốt trong chat ngày 2026-12-08.

## Quyết định (sửa nếu bạn muốn khác)
- Chuyển `prototype-setup` và `screenshot-prototype` sang `plugins/prototype/`. Tên gọi đổi thành `prototype:screenshot-prototype`.
- `unmoderated-test-builder` ở lại `product-workspace`: đó là skill nghiên cứu.
- Không viết `prototype-test-prep`: `unmoderated-test-builder` đã làm việc đó.

## Global Constraints
- `SKILL.md` viết tiếng Anh, tối đa 40 dòng; `description` bắt đầu bằng "Use when" và có trigger tiếng Việt.
- Frontmatter: `name` trùng tên folder, `description`, `license: MIT`.
- Skill đọc `AGENTS.md` và `rules/` của project; nội dung riêng của Urban Farm không được đưa vào.
- Làm trên git worktree tách từ branch `prototype-setup`. Không đụng folder làm việc đang ở `participant-name`.
- Version: `prototype` 1.0.0, `product-workspace` 1.10.0.

## Review Focus
- Project không do `prototype-setup` tạo (không có `rules/`): skill phải nói rõ và dừng hoặc đề nghị setup, không tự đoán.
- Hai skill cùng khớp một câu ("review prototype"): mô tả phải phân biệt coded prototype với prototype từ ảnh chụp.
- Đã cài `product-workspace` nhưng chưa cài `prototype`: README phải ghi lệnh cài, vì `screenshot-prototype` sẽ biến mất khỏi plugin cũ.
- Không có file Figma: `ds-extract-tokens` đọc từ CSS hoặc ảnh và đánh dấu giá trị đoán.
- Skill không được báo "xong" khi chưa chạy được check.

---

### Task 1: Tạo plugin và chuyển hai skill

**Files:**
- Create: `plugins/prototype/.claude-plugin/plugin.json` (`name: prototype`, `version: 1.0.0`)
- Create: `scripts/check-skills.sh`
- Move (`git mv`): `plugins/product-workspace/skills/{prototype-setup,screenshot-prototype}` → `plugins/prototype/skills/`
- Modify: `.claude-plugin/marketplace.json`, `.claude/settings.json` (`"prototype@skills": true`), `README.md` (dòng bảng và lệnh cài), `plugins/product-workspace/.claude-plugin/plugin.json`

**Interfaces:** Produces: `sh scripts/check-skills.sh` — im lặng và exit 0 khi mọi `plugins/prototype/skills/*/SKILL.md` đạt Global Constraints (tên, "Use when", ≤40 dòng) và plugin có trong `marketplace.json`.

- [ ] Viết `scripts/check-skills.sh`; chạy, kỳ vọng FAIL (chưa có plugin).
- [ ] Tạo plugin, `git mv`, sửa các file đăng ký; sửa `description` của hai skill thành "Use when…".
- [ ] `sh scripts/check-skills.sh` im lặng; `bash plugins/prototype/skills/prototype-setup/scripts/test.sh` đạt 6/6; `grep -rn "screenshot-prototype" plugins/product-workspace` chỉ còn chỗ nhắc tên trong `unmoderated-test-builder`.
- [ ] Commit `prototype 1.0.0: new plugin, move setup and screenshot skills`.

### Task 2: `prototype-screen` và `prototype-verify`

**Files:** Create `plugins/prototype/skills/{prototype-screen,prototype-verify}/SKILL.md`

- [ ] `prototype-screen` ("Use when adding or changing a screen in a coded prototype"): đọc `AGENTS.md` và rules liên quan → chọn template, không khớp thì dừng → đọc `patterns/` → build đủ trạng thái, giá trị lấy từ `data/` → gọi `prototype-verify`.
- [ ] `prototype-verify` ("Use before saying a coded prototype is done or sending it to a test"): chạy `check.js` và test của project → chạy qua local server, không mở file trực tiếp → đi hết flow ở 375px → thử input rỗng và sai, Tab bằng bàn phím → nhìn bằng mắt chỗ chữ đè nhau (test qua vẫn có thể sót) → ghi `KNOWN-GAPS.md`, báo phần chưa kiểm tra.
- [ ] `sh scripts/check-skills.sh` im lặng. Commit.

### Task 3: `ds-audit` và `ds-extract-tokens`

**Files:** Create `plugins/prototype/skills/{ds-audit,ds-extract-tokens}/SKILL.md`

- [ ] `ds-audit`: bảng token/component **có · thiếu · có mà không dùng được**, đối chiếu với màn hình cần build; mỗi dòng kèm file hoặc node làm bằng chứng; không sửa gì.
- [ ] `ds-extract-tokens`: nguồn theo thứ tự Figma → CSS có sẵn → ảnh (đánh dấu `guessed`); ghi vào `design-system/tokens/tokens.css`; đo contrast các cặp chữ/nền (≥4.5:1), báo cặp trượt, không tự đổi màu thương hiệu.
- [ ] `sh scripts/check-skills.sh` im lặng. Commit.

### Task 4: `ds-wrap-component` và `ds-docs-page`

**Files:** Create `plugins/prototype/skills/{ds-wrap-component,ds-docs-page}/SKILL.md`

- [ ] `ds-wrap-component`: viết test lỗi trước → dùng element native cho bàn phím và screen reader → nội dung là prop, không để chữ mẫu → thử chữ dài, ảnh hỏng, không sửa file vendor bằng tay.
- [ ] `ds-docs-page`: trang web desktop (không phải khung mobile), mỗi mục sidebar một trang theo `#hash`; token đọc từ `tokens.css`; mỗi component có dùng khi nào, tránh khi nào, trạng thái, code, a11y, lỗi đã biết.
- [ ] `sh scripts/check-skills.sh` im lặng. Commit.

### Task 5: Thử và đẩy lên

- [ ] Dựng project trống bằng `setup.js` trong scratchpad, làm theo `prototype-screen` rồi `prototype-verify` để thêm một màn hình; sửa chỗ hướng dẫn bị hổng.
- [ ] Push branch. Mở PR và merge **chỉ khi bạn đồng ý**; sau merge chạy `claude plugin marketplace update skills` và `claude plugin install prototype@skills --scope user`.
