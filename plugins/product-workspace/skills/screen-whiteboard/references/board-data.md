# Board data (JSON)

```json
{
  "title": "Cognitive walkthrough",
  "subtitle": "App name · device · app version",
  "assetsBase": "../assets/",
  "tag": "CW-",
  "levelWord": "",
  "journeys": [
    { "title": "Journey 1 - Find and order", "code": "J1", "dir": "journey-1-find-and-order",
      "screens": [["01-grab-home", "Grab home"], ["02-food-section", "Food section"]] }
  ],
  "levels": { "pass": { "n": "Passes", "c": "#B7E3B0" }, "fail": { "n": "Fails", "c": "#FF9E94" } },
  "notes": [
    { "n": 1, "level": "fail", "at": "J1-01", "t": "Will the user notice the action?",
      "rows": [["Why", "The entry sits among many services."]],
      "pins": [["J1-01", 0.10, 0.22]] }
  ]
}
```

| Field | Meaning |
|---|---|
| `title`, `subtitle` | Heading on the board. `pageTitle` sets the browser tab (default: title + " whiteboard") |
| `assetsBase` | Path from the output folder to the screenshots. Default `../assets/` |
| `journeys[]` | `device` optional: `"desktop"` draws each screen wide, in its real shape (default is a phone frame, which crops a desktop screenshot). `code` (no hyphen), `dir` under the assets folder, `screens` as `[file without .jpg, label]`. Screen ids are `<code>-01`, `-02`... in order. Titles like "Journey 1 - Name" give short filter labels |
| `levels` | Key to `{ "n": name, "c": colour }`. The legend shows the levels in use |
| `levelWord` | Optional word before the key, for numbered scales: "Severity" prints "Severity 2 · Minor" |
| `tag` | Prefix of note numbers: `CW-01`. Default `N-` |
| `notes[]` | `n` unique whole number, `level`, `at` (screen carrying the note), `t` short title, `rows` optional `[label, text]` pairs |
| `notes[].pins` | `[screen id, x, y]`, x and y as fractions (0 to 1). At least one pin must be on the `at` screen |

A pin on another journey's screen is hidden while the Journey filter is on, because its note belongs to the other journey.

## The board

Scroll or drag to move, Ctrl/⌘ + scroll or pinch to zoom, click a note or pin to follow it, `0` fits all. The script embeds 200 px fallback screenshots (macOS `sips`) so small previews work; for sharp images open the file in a browser with the screenshots folder in place. Previews may refuse files above about 0.7 MB.
