---
name: ds-audit
description: "Use when asking what a design system or Figma file already has and what is missing before building screens. Triggers: 'audit the design system', 'what is missing', 'còn thiếu component gì', 'kiểm tra design system'."
license: MIT
---

# Design system audit

Read only: change nothing.

1. Find the sources: Figma file, token CSS, component code. Say which you could not open.
2. List the screens to be built, and the tokens and components they need. No screens given: ask, or audit against a generic app and say so.
3. Check each item in the source. Open the component; a name alone proves nothing (hard-coded sample content or no keyboard support makes it unusable).
4. Give one table: item · have / missing / present but unusable · evidence (file:line or Figma node) · screens that need it.
5. End with the build order: what blocks the most screens first.
