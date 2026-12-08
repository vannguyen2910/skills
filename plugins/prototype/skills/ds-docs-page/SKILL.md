---
name: ds-docs-page
description: "Use when making or updating the documentation web page of a design system. Triggers: 'design system page', 'component docs', 'trang design system', 'tài liệu component'."
license: MIT
---

# Design system docs page

A desktop web page, not a phone mock-up. One HTML file in the project's `design-system/` folder.

- Sidebar: overview, foundations, components, templates, patterns. Each link shows its own page (`#hash`), not one long scroll.
- Token tables are read from the token CSS at run time, so they cannot drift. Measure contrast the same way.
- Each component: live example, when to use, when to avoid, states, code, accessibility, known issues, status.
- Examples use the real components, never a redrawn copy.

Document only what exists; mark the rest missing. Serve it locally, open every sidebar link and check the console before saying it is done.
