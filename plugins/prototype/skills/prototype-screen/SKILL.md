---
name: prototype-screen
description: "Use when adding or changing a screen or flow step in a coded prototype that has AGENTS.md and rules/. Also use for the visual steps before a screen: moodboard, visual direction, key screens from a concept sketch (prompts in references/ui-visual-prompts.md). Triggers: 'add a screen', 'build this screen', 'thêm màn hình', 'làm màn hình', 'moodboard', 'visual direction', 'key screens'."
license: MIT
---

# Prototype screen

The project's `AGENTS.md` and `rules/` win over this card. If there is no `rules/` folder, say so and offer `prototype-setup`; do not guess the rules. (The visual prompts in `references/ui-visual-prompts.md` do not need `rules/`.)

1. Read `AGENTS.md`, then the rule files its table lists for adding a screen.
2. Check `rules/scope.md`. A screen outside the flow: ask first.
3. Pick a template from `templates/` after reading its top comment. If templates exist and none fits, say so and stop. If there are none yet, say so and build the screen plainly.
4. Read the matching file in `patterns/`. List the states it needs: empty, loading, error, success.
5. Build with the components in `design-system/components/`. Values come from `data/`, styles from the tokens. A missing component: use `ds-wrap-component`.
6. Link the screen into the flow, both forward and back.
7. Run `prototype-verify` before saying it is done.

Before this card, if the user has only a sketch and no visual direction yet, use the prompts in `references/ui-visual-prompts.md` (mood words, extend the board, visual direction, key screens).

Report every `[to confirm]` you had to decide.
