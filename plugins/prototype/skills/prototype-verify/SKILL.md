---
name: prototype-verify
description: "Use when about to say a coded prototype or screen is done, or before sending it to a usability test. Triggers: 'is it working', 'check the prototype', 'screens don't work', 'kiểm tra prototype', 'trước khi test'."
license: MIT
---

# Prototype verify

1. Run the project's checks (`node design-system/tests/check.js` and any browser test page). No checks in the project: say so.
2. Open through a local server (`python3 -m http.server <port> -d <project>`). A file opened or previewed directly can be blank because scripts do not load.
3. Walk the whole flow at 375px wide. Read the console for errors.
4. Try what a participant will: empty and wrong input, double tap on submit, back, reload in the middle, a deep link to a later step.
5. Tab through with the keyboard.
6. Look at screenshots yourself for overlapping or clipped text and broken images. Passing tests do not show these.
7. Write unbuilt and unchecked things in `KNOWN-GAPS.md`.

Report: what passed, what failed with the evidence, what you did not check. Never say done while a check fails or could not run.
