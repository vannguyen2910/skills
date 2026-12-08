---
name: ds-extract-tokens
description: "Use when design tokens must be taken from a Figma file, existing CSS or screenshots into tokens.css. Triggers: 'extract tokens', 'lấy token từ Figma', 'tạo tokens.css'."
license: MIT
---

# Extract tokens

1. Source, in this order: Figma variables and styles, existing CSS, screenshots. Mark every value read from a screenshot with a `/* guessed */` comment.
2. Write `design-system/tokens/tokens.css` (or the file the project already uses): colour, spacing, radius, type. Keep the source's names. Look at the file first and keep tokens already in use.
3. Measure contrast of each text/background pair that screens use: 4.5:1, or 3:1 for large text.
4. Report pairs that fail and propose a darker or lighter value. Do not change brand colours without a yes.
5. Run the project's token check, and report values still hard-coded in the code.
