---
name: task-analysis
description: "Task analysis of an app's core functions in a product workspace: goal, plan, steps, screens, effort and friction, assumed kept apart from tested. Use for task analysis, task breakdown, 'phân tích tác vụ', 'phân tích task'."
license: MIT
---

# Task analysis

What the user is trying to do, the steps it takes, and where effort or friction may appear, for each core function of a product workspace (has `AGENTS.md`, `work/`). `AGENTS.md` rules win over this skill. This is a flat step breakdown: do not call it Hierarchical Task Analysis unless the owner asks for subtasks and has a source they have checked.

Draft method: used on one project so far. A journey map or a flow diagram is another skill's job (`customer-journey-map`, `build-process-map` in the toolkit).

## Before you start
1. Read `AGENTS.md`, `context/*.md` and the data rules. Never read `_personal/` or `work/sources/_raw-private/`. If the data rules say the AI does not analyse data or write findings, say so and let the owner choose who drafts.
2. Gather what exists: `work/current-user-flow/`, the screens in `work/assets/`, `work/heuristic-evaluation/index.md` and `friction.json`. With neither flows nor screens, ask the owner to walk through the steps; do not reconstruct an app from memory.
3. Ask the owner, one question at a time, for what no file answers: who the user is, the goal of each core function, and what the user expects.

## Steps
1. Use the existing task analysis document; otherwise copy `references/task-analysis-template.md` to `work/task-analysis/index.md`. In an existing one, change only the task analysis sections and keep the rest (journey map, notes) as it is.
2. One `## Task analysis N: <function>` section per core function: goal, plan, step table.
   - A step is something the user does toward the goal, not one tap. About 5 to 9 per function.
   - **Screens:** every screen the step uses, ids in full (`J1-01, J1-02`). No screen captured: leave it empty. Do not link one just to fill the cell.
   - **Effort:** Low, Medium or High, as defined in the document. **Basis:** `Assumed` until the owner gives test evidence. Never turn an assumption into a user reaction or a figure.
   - **Findings:** the `UX-` tags that bear on the step, taken from the heuristic evaluation. No new findings here.
3. Under **What to check next**, one line per assumption that matters and how to test it.
4. With a `friction.json`, add the counts per step:
   ```
   python3 <this skill>/scripts/rollup.py <task analysis index.md> --friction work/heuristic-evaluation/friction.json
   ```
   It owns the `## Friction by step` section: change the Screens cells or the counts and run again, never edit it by hand. Its totals must equal the journey totals that `friction-count` printed. It needs the sibling `friction-count` skill. Without counts, skip this step; do not count here.
5. Rebuild the report if the toolkit exists, and add a row to the AI-use log if the project has one.
6. Tell the owner: which statements are assumed, steps without a screen, screens not linked to a step, and steps merged in the friction table because they share a screen.

## Hard rules
- The AI drafts, the owner decides.
- Steps come from the flows, the screens or the owner. If one is missing, ask.
- The body is for readers: no file paths, tool or skill names, or item codes; `UX-` tags and screen ids are the only codes.
