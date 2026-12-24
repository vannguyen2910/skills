# skills

Single source of truth for my skills. Installed at user scope, so every repo can use them.

## Install

Run these once on your machine:

```bash
claude plugin marketplace add vannguyen2910/skills
```

```bash
claude plugin install teaching@skills --scope user
```

Replace `teaching` with `vietnamese-writing`, `product-workspace` or `prototype` for the other plugins.

### Auto-update

Third-party marketplaces do not update by default. Turn it on once: in Claude Code run `/plugin`, open the **Marketplaces** tab, select `skills`, and enable auto-update. After that, new versions arrive at the start of a session.

If you open this repo in Claude Code and trust the folder, `.claude/settings.json` registers the marketplace with auto-update already on. You still run the install command above once.

| Plugin | Skills |
|---|---|
| vietnamese-writing | vi-edit (entry point: runs the whole chain + lint), vi-voice, style-guide-vi, grammar-checker-vi, translationese-cleaner-vi, humanizer-vi, vietnamese-copy-polish, vietnamese-transcript-cleaner, vietnamese-voice-dictionary, viet-font-kit |
| teaching | teaching-slide-deck, notes-audit, landing-page, review, mentoring-training, training-course-designer, course-restructure, topic-research, slide-visuals, build-lesson, learning-loop, review-submission, programme-playback, teaching-video (+ agent lesson-judge) |
| product-workspace | product-workspace, competitor-research, stakeholder-map, pestel-analysis, survey, interview, user-voice-synthesis, friction-count, task-analysis, screen-whiteboard, screens-from-recording, heuristic-evaluation, research-report, unmoderated-test-builder |
| prototype | prototype-setup, prototype-screen, prototype-verify, screenshot-prototype, ds-audit, ds-extract-tokens, ds-wrap-component, ds-docs-page |

Rules: reusable skill -> here. Skill tied to one repo -> that repo's `.claude/skills/`.
Edit here, then `claude plugin marketplace update skills` (local path: edits are live after restart).

Five skills of product-workspace (stakeholder-map, pestel-analysis, survey, interview, user-voice-synthesis) are also shipped inside the course workspace-template. After editing them, run `scripts/sync-to-toolkit.sh` (`--check` to see drift).

Not included on purpose: `customer-journey-map` (CC BY-NC-SA 4.0 upstream, no commercial use without permission).
