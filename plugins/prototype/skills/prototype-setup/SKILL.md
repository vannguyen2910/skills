---
name: prototype-setup
description: "Use when starting a new coded prototype or adding AI build rules to one: folders, AGENTS.md, rules/ and a token check. Triggers: 'set up a prototype', 'set up rules for AI', 'để AI build đúng', 'tạo folder rules', 'khởi tạo prototype'."
license: MIT
---

# Prototype setup

Gives a prototype the structure that keeps AI builds consistent. For a prototype made from screenshots, use `screenshot-prototype` instead.

1. Run `node <this skill>/scripts/setup.js <project folder>`. It never overwrites: for each `kept` line, tell the person and offer to merge. A kept `AGENTS.md` still needs the rules table, or the check fails.
2. Ask for what is marked `[to confirm]` in `rules/`: research question, flow, design source, screen width. Leave unanswered ones marked.
3. If there is a design source, replace the starter values in `design-system/tokens/tokens.css`. In a Claude project with `CLAUDE.md` but no import of `AGENTS.md`, add the line `@AGENTS.md`.
4. Run `node design-system/tests/check.js` in the project. Silent means pass.

The rules are a starting point. Change them to fit the project: a rule nobody can check is better deleted.
