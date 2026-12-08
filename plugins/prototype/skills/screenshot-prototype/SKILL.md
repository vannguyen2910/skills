---
name: screenshot-prototype
description: "Use when turning app screenshots into one clickable prototype HTML file with hotspots, or checking such a file before a usability test (not a coded prototype). Triggers: 'prototype from screenshots', 'clickable prototype', 'hotspot', 'dựng prototype từ ảnh chụp màn hình'."
license: MIT
---

# Screenshot prototype

For a product that already exists and can be captured. For a new design from a PRD, this is the wrong skill. In a product workspace, `AGENTS.md` rules win.

The output is one `.html` file that works by double-click and reports screen changes and taps to a parent page (`screen-proto@1`), so a test tool can use it. On a desktop the mouse wheel and arrow keys act as swipes.

## Before you start
- Screens as `work/assets/<journey>/NN-name.jpg`. Only a recording: run `screens-from-recording` first.
- Personal data must be blurred. Never read `_personal/` or `work/sources/_raw-private/`.
- Ask which tasks participants will do; the routes follow from them.

## Draft
1. Look at every screen. Measure each hotspot as fractions of the image (x, y, w, h from 0 to 1), for example from copies with a ruler drawn on them kept in the scratch folder.
2. Write `spec.json`: `{ "title", "start", "screens": [{ "id": "J1-01", "image": "...", "hotspots": [{ "x", "y", "w", "h", "gesture": "tap|swipe-up|swipe-down", "to": "J1-02" }] }] }`. `"to": null` shows "This part is not in the test version".
3. `node <this skill>/scripts/make.js spec.json <out>.html` (macOS). It never overwrites a file.

Or the owner draws them: run `python3 -m http.server 8011 -d <this skill>/app` and open `http://127.0.0.1:8011/builder.html`. **Open prototype** edits an exported file.

## Review (always, before handing over)
1. `node <this skill>/scripts/review.js <file>.html J1-01:J1-11` with one `from:to` per task.
2. Then by eye, which the script cannot see:
   - taps a participant will likely try that do nothing (options, icons, close arrows, tabs, scrolling): give each a hotspot, `to: null` if not captured;
   - two screens whose data does not match (other item, price, session);
   - a required button missing from the captured screen;
   - the same control behaving differently on two screens, or "back" returning to the wrong one;
   - personal data still readable.
3. Report each problem with a severity for the test (0 to 4), and separate faults of the prototype from problems of the real product.

## Add it to the report (when the owner asks)
1. Put the file in `work/<name>/` (for example `work/current-prototype/`). Move it there, so the project holds one copy.
2. Write `work/<name>/index.md` with front matter `type: "prototype"`, `title`, `stage`, `status: "draft"`, a one-sentence `summary`, `supports: []`, `embed: true` and `media: ["<file>.html"]`.
3. In the body: what it covers (journey, from, to), stand-ins and screens not captured, personal details still visible, and the limits (a chain of pictures: no free browsing, typing, loading or real payment).
4. Rebuild the report and open the card to check the prototype runs inside it.

It stays `draft` until the owner has checked the hotspots and every screen. A test tool may keep its own copy of the file: after any edit, tell the owner to replace that copy too.

## Rules
- "Publish" can mean "add to my report" or "put online". Adding to the report puts nothing online. Putting it online needs the owner's explicit yes, after they have checked every screen.
- Mark every stand-in hotspot (one that fakes something not captured) and tell the owner.
- List the screens still to capture.
- Never publish the file: anyone who has it sees every screenshot.
- It has only been checked in desktop browser emulation. The owner tries it on a real phone in a pilot.
- Log AI use if the project keeps a log.
