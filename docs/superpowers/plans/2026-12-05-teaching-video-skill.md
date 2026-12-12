# teaching-video Skill Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A `teaching-video` skill in the `teaching` plugin that turns a Zoom recording plus one `video.json` into a consistent teaching video.

**Architecture:** Python scripts (stdlib + ffmpeg) validate `video.json`, cut and blur the source into clips, and hand a resolved `props.json` (video + theme) to one shared Remotion engine. All look lives in `theme/theme.json`; each video folder holds only its own `video.json`.

**Tech Stack:** Python 3 stdlib (`unittest`), ffmpeg/ffprobe, Node 24, Remotion 4.0.528.

**Spec:** `docs/superpowers/specs/2026-12-05-teaching-video-skill-design.md`

## Global Constraints

- Skill root `S = plugins/teaching/skills/teaching-video` in `/Users/winnie.nguyen/Developer/skills`.
- Remotion packages pinned to exactly `4.0.528`; installed in `~/.cache/teaching-video`, never in a repo.
- No Python third-party packages. This ffmpeg has no `drawtext`.
- All on-video text is English. `SKILL.md` and references are Vietnamese and pass `vi-edit` lint.
- Every `subprocess` call takes an argument list (paths contain spaces).
- No commit or push until Winnie asks. Each task ends at a green test run instead.
- Source to migrate: `V1 = /Users/winnie.nguyen/Developer/ai-design-workflow-class/ai-design-workflow/.claude/worktrees/keen-williams-6f7774/demo/lesson-01` (`video-src/` holds the approved Practice 1.1 engine, cut config, captions, actions; `practice-1.1-walkthrough.mp4` is the approved v2, 210.05s).
- Test command `T`: `python3 -m unittest discover -s $S/scripts/tests -v`

## Review Focus

- A zoom or mark time past the end of its clip: `validate` names the item and fails, instead of silently never showing.
- A banned range overlapping a segment by 0.1s: `cut` writes nothing. Touching end-to-start is allowed.
- A blur that starts before a segment or ends after it: clipped to the segment, never dropped.
- Video folder path with spaces and Vietnamese characters: every command works.
- Face file shorter than the screen range after `faceOffset` (or offset pushing below 0): fails with both numbers.

## Files

| File | Responsibility |
|---|---|
| `S/scripts/spec.py` | Load, validate, time maths. Pure, no ffmpeg |
| `S/scripts/media.py` | ffmpeg/ffprobe: cut, blur, silence, sheets, stills |
| `S/scripts/video.py` | CLI, Remotion calls, theme draft and promote |
| `S/scripts/music.py` | Music bed of a given length |
| `S/scripts/tests/test_spec.py`, `test_media.py`, `test_cli.py` | Checks |
| `S/engine/package.json`, `S/engine/src/{index,cards,steps,marks}.jsx` | Remotion engine |
| `S/theme/theme.json` | The look |
| `S/SKILL.md`, `S/references/{zoom-recording,privacy,video-json,theme}.md` | Instructions |
| `plugins/teaching/.claude-plugin/plugin.json`, `README.md` | Version `1.6.0`, skill listed |

---

### Task 1: `video.json` model and validation

**Files:** Create `S/scripts/spec.py`, `S/scripts/tests/test_spec.py`

**Interfaces (Produces):**

`video.json` shape:

```json
{"type": "walkthrough", "kicker": "Practice 1.1", "title": "...", "highlight": ["publish", "it"], "subtitle": "...",
 "outro": {"title": "Is your page live?", "highlight": ["live?"], "lines": ["..."]},
 "sources": {"screen": "raw/screen.mp4", "face": "raw/face.mp4"}, "faceOffset": 0.0, "audioFrom": "face",
 "silence": {"min": 1.5, "keep": 0.4},
 "blurRegions": {"finder": [535, 250, 760, 715]}, "blurs": [["finder", 44.05, 66.5]],
 "banned": [[76, 81.5]], "privacyNote": "",
 "items": [{"part": "Set up the project folder"},
   {"id": "s01", "caption": "...", "out": 12, "ranges": [[10, 40]], "zoom": [[7.8, 11.6, 1.7, 640, 380]], "marks": [["click", 2.2, 135, 714, "label"]]}],
 "themeVersion": null}
```

- Mark forms: `["click",t,x,y,label]`, `["type",t,dur,x,y,label]`, `["tag",t,dur,x,y,label]`, `["box",t,dur,x,y,w,h,label]`. Zoom: `[start,end,zoom,x,y]`. Mark/zoom times are output seconds of the clip; blurs/banned/ranges are screen-source seconds; coordinates are 1920x1080 source pixels.
- `type: "explain"` items have no `out` (speed 1) and may set `face`: `br|bl|tr|tl|none`.
- `load(path: Path) -> dict` (validated), `class SpecError(Exception)`
- `validate(v: dict) -> None`
- `duration(item: dict) -> float`: `out`, else sum of range lengths
- `blur_windows(v, rng: list) -> list[tuple[box, start, end]]`: relative to `rng` start, clipped to it
- `output_time(v, source_t: float, timing: dict) -> float | None`: position in the final video, counting intro and section cards
- `keep_ranges(span: list, silences: list, min_len=1.5, keep=0.4) -> list`

- [ ] **Step 1: Write failing tests** (`base()` helper returns the minimal valid walkthrough above)

```python
def test_banned_overlap_fails(self):
    v = base(banned=[[39.9, 41]]); self.assertRaisesRegex(SpecError, "s01", validate, v)
def test_banned_touching_ok(self):
    validate(base(banned=[[40, 41]]))
def test_mark_after_clip_end_fails(self):
    v = base(); v["items"][1]["marks"] = [["click", 12.5, 1, 1, "x"]]; self.assertRaisesRegex(SpecError, "s01", validate, v)
def test_unknown_blur_region_fails(self):
    self.assertRaises(SpecError, validate, base(blurs=[["nope", 1, 2]]))
def test_empty_privacy_needs_note(self):
    self.assertRaises(SpecError, validate, base(blurs=[], banned=[], privacyNote=""))
def test_blur_clipped_to_range(self):
    v = base(blurs=[["finder", 5, 15], ["finder", 35, 99]])
    self.assertEqual([(s, e) for _, s, e in blur_windows(v, [10, 40])], [(0, 5), (25, 30)])
def test_output_time_counts_cards_and_speed(self):
    self.assertAlmostEqual(output_time(base(), 25, {"intro": 4, "section": 3, "outro": 5}), 4 + 3 + 6)
def test_keep_ranges_shortens_long_silence(self):
    self.assertEqual(keep_ranges([0, 20], [[5, 10], [12, 13]]), [[0, 5.2], [9.8, 20]])
def test_explain_duration_is_range_sum(self):
    self.assertEqual(duration({"ranges": [[0, 5], [8, 10]]}), 7)
```

- [ ] **Step 2:** Run `T`. Expected: import error for `spec`.
- [ ] **Step 3:** Implement `spec.py` to those signatures. Every `SpecError` message names the item id or field. `keep_ranges` keeps `keep/2` on each side of a silence longer than `min_len`.
- [ ] **Step 4:** Run `T`. Expected: PASS.

### Task 2: ffmpeg layer

**Files:** Create `S/scripts/media.py`, `S/scripts/music.py`, `S/scripts/tests/test_media.py`

**Interfaces:**
- Consumes: Task 1.
- Produces: `probe(path) -> dict(duration, width, height, has_audio)`; `cut(v, vdir: Path, only: list[str]=()) -> dict[id, seconds]` writing `out/public/<id>.mp4` (and `<id>_face.mp4`); `detect_silence(path, noise_db=-35, min_len=1.5) -> list[[s,e]]`; `sheets(src, out_dir, start, end, step) -> list[Path]`; `grab(video, times, out_jpg, cols=3)`; `music.make(seconds: float, out: Path)`.

- [ ] **Step 1: Write failing tests** on a 12s `testsrc2` + tone file generated by ffmpeg inside a temp dir named `video thử 1`:

```python
def test_cut_walkthrough_speeds_to_out(self):   # ranges [[0,4],[6,10]], out 4
    cut(v, d); self.assertAlmostEqual(probe(d/"out/public/s01.mp4")["duration"], 4, delta=0.1)
    self.assertFalse(probe(d/"out/public/s01.mp4")["has_audio"])
def test_cut_explain_keeps_audio_and_face(self):
    cut(v2, d); self.assertTrue(probe(d/"out/public/e01.mp4")["has_audio"]); self.assertTrue((d/"out/public/e01_face.mp4").exists())
def test_face_too_short_fails(self):            # faceOffset 5
    self.assertRaisesRegex(SpecError, "face", cut, v3, d)
def test_banned_writes_nothing(self):
    self.assertRaises(SpecError, cut, bad, d); self.assertFalse((d/"out/public").exists())
def test_detect_silence_finds_gap(self):        # tone muted 4s..8s
    [(s, e)] = detect_silence(src); self.assertAlmostEqual(s, 4, delta=0.2); self.assertAlmostEqual(e, 8, delta=0.2)
def test_sheets_written(self):
    self.assertTrue(sheets(src, d/"out/sheets", 0, 12, 1)[0].exists())
def test_music_length(self):
    make(7, d/"bg.wav"); self.assertAlmostEqual(probe(d/"bg.wav")["duration"], 7, delta=0.1)
```

- [ ] **Step 2:** Run `T`. Expected: import errors.
- [ ] **Step 3:** Implement. `cut` starts from `V1/video-src/cut.py` (split/crop/`gblur=sigma=14:steps=3`/overlay with `enable=between`, concat, `setpts`, `fps=30`, CRF 18); it validates everything before the first ffmpeg run. Audio only for explain, from `audioFrom`. `music.make` is `V1/video-src/music.py` with length and path as arguments (same seed and chords). `sheets` tiles 3x4 at 640x360, draws a grid line every 240 source px (`drawgrid`), and burns each tile's source time as digits built from `drawbox` calls (3x5 pixel font).
- [ ] **Step 4:** Run `T`. Expected: PASS. Open one sheet and confirm the times are readable.

### Task 3: Theme and Remotion engine

**Files:** Create `S/theme/theme.json`, `S/engine/package.json`, `S/engine/src/{index,cards,steps,marks}.jsx`

**Interfaces:**
- Consumes: clips from Task 2.
- Produces: composition id `video`, 1920x1080, props `{"video": <video.json with parts numbered and durations filled>, "theme": <theme.json>}`; length from `calculateMetadata`; media read through `staticFile` from the public dir (`<id>.mp4`, `<id>_face.mp4`, `bg.wav`).

`theme.json`, version 1:

```json
{"version": 1, "fps": 30,
 "colors": {"ink": "#14123A", "indigo": "#4A3FEF", "lime": "#DDF247", "soft": "#ECEAFF", "lavender": "#A59FF7", "dark": "#0C0A26", "sectionLight": "#FBFFE0", "sectionMid": "#EAF98C"},
 "font": "Manrope",
 "timing": {"intro": 4, "section": 3, "outro": 5},
 "cursorLabels": {"cover": "Follow along", "outro": "Your turn"},
 "face": {"corner": "br", "size": 300, "margin": 40, "radius": "50%", "border": 6},
 "music": {"volume": 0.16}}
```

- [ ] **Step 1:** Split `V1/video-src/index.jsx`: `marks.jsx` (camera, Pointer, Pill, Mark), `cards.jsx` (Cover, Section, Outro, Orb, Words, Cursor), `steps.jsx` (walkthrough step; explain step), `index.jsx` (sequence, music, `registerRoot`). Replace every literal colour, duration, cursor label and the font with theme values; every title and line with `video` values. Section shows `PART n OF N` and N progress bars. Font loads by name via `getAvailableFonts()` from `@remotion/google-fonts` under `delayRender`; an unknown name throws.
- [ ] **Step 2:** Explain step: clip full frame with its audio, face clip in a masked box at `item.face ?? theme.face.corner` (`none` hides it), caption band only if `caption` is set. Music is silent during explain steps, with 0.5s fades at their edges.
- [ ] **Step 3:** Verified by Task 4 `preview` and Task 5. Check now: `grep -nE "#[0-9A-Fa-f]{6}" $S/engine/src` prints only alpha-suffix concatenations on theme values, no hex literals.

### Task 4: CLI, preview, theme draft and promote

**Files:** Create `S/scripts/video.py`, `S/scripts/tests/test_cli.py`

**Interfaces:**
- Consumes: Tasks 1 to 3.
- Produces: `python3 $S/scripts/video.py <command>`:

| Command | Behaviour |
|---|---|
| `setup` | Copy `engine/package.json` to the cache, `npm install` |
| `new <dir> --type walkthrough\|explain` | Folder with `video.json` template, `raw/`, `.gitignore` (`raw/`, `out/`). Refuses an existing `video.json` |
| `sheets <dir> [--from --to --step]` | Sheets of the screen source in `out/sheets/` |
| `silence <dir> --from --to` | Print `ranges` JSON from `keep_ranges(detect_silence(...))` on the audio source |
| `cut <dir> [ids...]` | Task 2 `cut` |
| `preview [--draft]` | Sample props mixing a walkthrough step with all four mark types and an explain step with face, over `testsrc2` clips; stills of cover, section, both steps, outro into one `preview.jpg` under the cache; print its path |
| `render <dir> [--draft]` | Cut if clips are missing, make music, write `out/props.json`, sync engine src to cache, run Remotion with `--props` and `--public-dir`. Output `out/<dirname>.mp4` (`.draft.mp4` with `--draft`). Non-draft writes `themeVersion` back into `video.json` |
| `check <dir> [--draft]` | `out/check/*.jpg`: each mark, each card, 0.1s inside each blur start and end that lands in the video; print times |
| `cutlist <dir>` | Write `cut-list.md`: table of ranges, seconds, captions; banned and blurred list. No dash characters |
| `promote --root <repo>` | Requires `theme.draft.json`; version = current + 1; replace `theme.json`; list every `video.json` under root with older `themeVersion` |

- [ ] **Step 1: Write failing tests** (theme dir overridable via env `TEACHING_VIDEO_THEME`):

```python
def test_new_then_refuses_overwrite(self):
    self.assertEqual(run("new", d, "--type", "explain").returncode, 0); self.assertNotEqual(run("new", d, "--type", "explain").returncode, 0)
def test_promote_without_draft_fails(self):
    self.assertNotEqual(run("promote", "--root", d).returncode, 0)
def test_promote_bumps_and_lists_old(self):   # theme v1, draft present, one video.json with themeVersion 1
    out = run("promote", "--root", d).stdout; self.assertIn("lesson-x", out); self.assertEqual(theme()["version"], 2); self.assertFalse(draft_path.exists())
def test_cutlist_has_no_dashes(self):
    run("cutlist", d); self.assertNotRegex((d/"cut-list.md").read_text(), "[–—]")
```

- [ ] **Step 2:** Run `T`. Expected: FAIL, no `video.py`.
- [ ] **Step 3:** Implement. Errors print one line from `SpecError` and exit 1. `render` without `setup` says to run `setup`.
- [ ] **Step 4:** Run `T` (PASS), then `video.py setup` and `video.py preview`. Open `preview.jpg`: cover, section, marks, face circle, outro all present.
- [ ] **Step 5:** Make `theme.draft.json` with `lime` set to `#FF7AB6`, run `preview --draft`, confirm pink; confirm `git diff --stat` shows `theme.json` unchanged; delete the draft.

### Task 5: Rebuild Practice 1.1 and try explain end to end

**Files:** Create `V1/practice-1.1/video.json`; move `V1/{raw,practice-1.1-walkthrough.mp4,cut-list.md}` under `V1/practice-1.1/` (v2 mp4 kept as `out/approved-v2.mp4`); modify `V1/README.md`; delete `V1/video-src/` only after Winnie accepts the rebuild.

- [ ] **Step 1:** Convert `cut.py` (regions, blurs, banned, segments), `captions.json`, `actions.json` and the card texts from `index.jsx` into `video.json`.
- [ ] **Step 2:** `render`, then `probe`: duration `210.05 ± 0.1`.
- [ ] **Step 3:** Run `check` on the new file, and `grab` the same times from `out/approved-v2.mp4`; compare pairs. Expected: same blurs, labels, positions, cards. Report every difference.
- [ ] **Step 4:** Rewrite `V1/README.md` for the single 3:30 video (step list matching the video, `CLAUDE.md`, AI push, public-data warning). Run `cutlist`.
- [ ] **Step 5:** Explain trial: temp folder, two generated sources (slide-like screen with no audio, "face" with tone and a 4s gap), `silence`, `render`, `check`. Expected: gap shortened to about 0.4s, face circle visible, audio present. State that no real Zoom recording was tried.

### Task 6: Skill text and plugin

**Files:** Create `S/SKILL.md`, `S/references/{zoom-recording,privacy,video-json,theme}.md`; modify `plugins/teaching/.claude-plugin/plugin.json` (`1.6.0`), `README.md` (add `teaching-video` to the teaching row)

- [ ] **Step 1:** `SKILL.md` under 60 lines. Description triggers: "dựng video", "edit video dạy học", "video Zoom", "đổi style video". Body: when to use; step order for each type (`new`, `sheets`, fill `video.json`, `cut`, `render`, `check`, `cutlist`); table "việc, file cần đọc"; theme flow; hard rules (never commit `raw/`, never write the Zoom passcode, always `check` and say what was not watched, never send a video anywhere).
- [ ] **Step 2:** References, each only its subject: Zoom settings including separate shared screen and active speaker files, plus a 1 minute test recording; privacy places listed in the spec; every `video.json` field from Task 1 with one example per type; every theme field and what it changes, and when to edit `engine/` instead.
- [ ] **Step 3:** Lint with `plugins/vietnamese-writing/skills/vi-edit/scripts/lint_vi.py` after running the `vi-edit` chain. Expected: 0 ERROR, or each remaining one explained.
- [ ] **Step 4:** Run `T` once more. Expected: all PASS.
