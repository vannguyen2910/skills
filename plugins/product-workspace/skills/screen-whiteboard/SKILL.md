---
name: screen-whiteboard
description: "Pan-and-zoom HTML whiteboard of app screenshots by journey with colour-coded sticky notes and pins. Use for annotating screens, cognitive walkthrough or usability test findings board, 'whiteboard', 'dán note lên màn hình'."
license: MIT
---

# Screen whiteboard

Draws screenshots in journey order, with a sticky note beside a screen, a numbered pin on the spot and a line between them. It only draws: the method that produces the notes decides what they mean. In a product workspace, `AGENTS.md` rules win.

For a Nielsen heuristic audit use `heuristic-evaluation`, which draws through this skill; for tap and swipe counts, `friction-count` adds a layer to that board.

## Before you start
1. Screens as `<assets>/<journey folder>/NN-name.jpg`, usually `work/assets/`. Only a recording: run `screens-from-recording` first. Readable personal data on a screen: ask for it to be blurred. Never read `_personal/` or `work/sources/_raw-private/`.
2. Know what the notes are and who wrote them. Do not invent notes, quotes or user reactions.

## Steps
1. Write `<name>.json` beside the document it belongs to (format: `references/board-data.md`). Agree the levels with the owner: what each colour means. Give each board its own tag (`CW-`, `UT-`). Screenshots from a desktop browser: set `"device": "desktop"` on that journey, or they are cropped into a phone frame.
2. Run:
   ```
   python3 <this skill>/scripts/board.py work/<name>/<name>.json --out work/<name>/<name>-whiteboard.html
   ```
3. Open it in a browser: try the Journey filter and check the pins by eye.
4. To show it on a report page, set `embed: true` and `media: ["<name>-whiteboard.html"]` in that page's front matter.
5. Tell the owner that pin positions are estimates, and where the files are.

## Rules
- Every level carries a name: meaning must not rest on colour alone.
- Edit the JSON and run again; never edit the HTML.
- About three notes per screen at most, or the rows get hard to read.
