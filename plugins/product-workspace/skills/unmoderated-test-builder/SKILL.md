---
name: unmoderated-test-builder
description: "Set up, publish and read an unmoderated usability test on a clickable prototype with the unmoderated test builder: study in markdown, screener, tasks, first-click, 5-second, SUS, results report with evidence ids. Use for 'usability test', 'unmoderated test', 'test link for participants', 'unmoderated test builder', 'utb', 'kiểm thử người dùng', 'tạo bài test'."
license: MIT
---

# Unmoderated test builder

The unmoderated test builder (command: `utb.py`) is the owner's own tool (a separate repository, not part of this plugin). This skill tells Claude how to use it for any project. In a product workspace, `AGENTS.md` rules win.

## Where the tool is
- Default: `~/Developer/unmoderated-test-builder` (or the folder in the environment variable `UTB_HOME`).
- If it is missing, ask the owner where it is or where to clone it from. Never write a copy of its code into a project.
- Its `README.md` has the one-time setup (a public site repo, a Google Sheet with the collector script, `utb.json`). Check `utb.json` exists before `publish` or `report`; if not, walk the owner through the README setup instead of guessing values.

## Before you start
- A prototype made with `screenshot-prototype` (a `screen-proto@1` file), reviewed and with the screens the tasks need. If a task needs a screen that is not captured, say so now.
- Tasks written in the participant's words, never naming a button or a menu.
- Participants are identified by a code only (`P01`). No names, emails or accounts.
- Read `context/data-rules.md`, `context/source-rules.md` and the research plan if the project has them.

## Steps
1. **Write the study.** Put it in `work/usability-test/study/<id>.md` (a folder without `index.md` is not a report card). Start from `<tool>/tools/templates/study.md`. Sections: Consent, Screener, Task, First click, Five second, Final (`sus: true` adds the 10-question SUS). Question lines: `- id | type | text | options`.
2. **Check it.** `python3 <tool>/tools/utb.py build <study.md>` names every mistake with its line. Fix them with the owner; do not weaken a check.
3. **Pilot.** Serve locally (`python3 -m http.server 8013 -d <tool>/web` after `build --out <tool>/web/study`) and have the owner try it on a real phone and a desktop.
4. **Publish, only with the owner's yes.** Run `publish <study.md>` without `--yes` first and show the owner the list of files that become public. Anyone with the link sees every screen, and the screens stay in the repository history. Add `--yes` only after the owner has looked at every screen and says yes in chat for this study.
5. **Collect.** The owner sends the link with each participant's code. Do one test run first and delete the test rows.
6. **Read results.** `report <study.md> --out <private folder>` reads the Sheet. The read key is the environment variable `UTB_READ_KEY`.
7. **Findings.** The owner writes findings in `<tool>/tools/findings-template.md` (severity 0 to 4, recommendation, evidence ids). Run `check findings.md --evidence results.md`. Use the `user-testing` skill for rating and recording.
8. **Close.** `unpublish <id> --yes` after the study, with the owner's yes.

## Rules
- Raw results and session files go in `work/sources/_raw-private/`. The AI does not read that folder. Only files the owner has checked and anonymised may move to `work/sources/anonymised/`.
- The AI never writes findings, severities or recommendations: it may propose them in chat. The owner decides.
- Never print, log or commit the read key, `utb.json` or the Sheet address. Do not put them in a project file.
- Never run `publish --yes` or `unpublish --yes` on your own initiative, and never push the site repository by other means.
- Every number carries its n. Say plainly that a few participants show problems, not how often they happen.
- Say what the prototype cannot test: free browsing, typing, loading, real payment.
- Log AI use if the project keeps a log.
