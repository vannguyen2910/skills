---
name: ds-wrap-component
description: "Use when adding a design system component to a coded prototype, or when a component is only a picture, cannot be used by keyboard or shows fixed sample content. Triggers: 'add a component', 'thêm component', 'nút không bấm được'."
license: MIT
---

# Wrap a component

1. Check `design-system/components/` first; do not make a second version.
2. Write the failing test: what it shows from its props, what happens on keyboard and click.
3. Build on a native element (`button`, `a`, `input`). A library part that only draws: lay the native control over it.
4. Every visible word, price and image is a prop. No sample content left behind.
5. Try long text, a missing image, an empty value and disabled. Check focus is visible and the tap target is at least 44px.
6. Do not edit vendor files by hand; put library changes in a script that can be run again after a re-export.
7. Run the tests, and record use, avoid and known issues where the project documents components.
