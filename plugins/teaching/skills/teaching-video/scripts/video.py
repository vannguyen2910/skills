#!/usr/bin/env python3
"""One entry point for the teaching-video skill."""
import argparse, json, os, shutil, subprocess, sys
from pathlib import Path

from media import audio_source, cut, detect_silence, ffmpeg, grab, probe, sheets
from music import make
from spec import SpecError, keep_ranges, load, output_time, resolve, timeline

SKILL = Path(__file__).resolve().parent.parent
THEME = Path(os.environ.get("TEACHING_VIDEO_THEME", SKILL / "theme"))
CACHE = Path(os.environ.get("TEACHING_VIDEO_CACHE", Path.home() / ".cache/teaching-video"))


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def read_theme(draft=False):
    path = THEME / ("theme.draft.json" if draft else "theme.json")
    if not path.exists():
        raise SpecError(f"không có {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def need_setup():
    if not (CACHE / "node_modules/remotion").exists():
        raise SpecError("chưa cài bộ dựng: chạy `video.py setup`")
    shutil.rmtree(CACHE / "src", ignore_errors=True)
    shutil.copytree(SKILL / "engine/src", CACHE / "src")


def remotion(*args):
    if subprocess.run(["npx", "remotion", *map(str, args)], cwd=CACHE).returncode:
        raise SpecError("Remotion lỗi, xem log phía trên")


def output_path(vdir, draft):
    return vdir / "out" / f"{vdir.name}{'.draft' if draft else ''}.mp4"


def cmd_setup(a):
    CACHE.mkdir(parents=True, exist_ok=True)
    shutil.copy(SKILL / "engine/package.json", CACHE / "package.json")
    if subprocess.run(["npm", "install", "--no-audit", "--no-fund"], cwd=CACHE).returncode:
        raise SpecError("npm install lỗi")


def cmd_new(a):
    d = Path(a.dir)
    if (d / "video.json").exists():
        raise SpecError(f"{d}/video.json đã có, không ghi đè")
    item = {"id": "s01", "caption": "What the viewer does", "ranges": [[0, 10]]}
    v = {"type": a.type, "kicker": "Practice", "title": "Video title", "highlight": ["title"], "subtitle": "",
         "outro": {"title": "Your turn", "highlight": ["turn"], "lines": []},
         "sources": {"screen": "raw/screen.mp4"}, "blurRegions": {}, "blurs": [], "banned": [],
         "privacyNote": "chưa soát, thay dòng này sau khi xem nguồn",
         "items": [{"part": "First part"}, item], "themeVersion": None}
    if a.type == "walkthrough":
        item.update(out=8, zoom=[], marks=[])
    else:
        v["sources"]["face"] = "raw/face.mp4"
        v.update(faceOffset=0.0, audioFrom="face", silence={"min": 1.5, "keep": 0.4})
    (d / "raw").mkdir(parents=True, exist_ok=True)
    (d / ".gitignore").write_text("raw/\nout/\n")
    write_json(d / "video.json", v)
    print(d / "video.json")


def cmd_sheets(a):
    d = Path(a.dir)
    src = d / load(d / "video.json")["sources"]["screen"]
    for page in sheets(src, d / "out/sheets", a.start, a.end or probe(src)["duration"], a.step):
        print(page)


def cmd_silence(a):
    d = Path(a.dir)
    v = load(d / "video.json")
    name = audio_source(v)
    offset = v.get("faceOffset", 0) if name == "face" else 0
    opts = v.get("silence", {})
    min_len, keep = opts.get("min", 1.5), opts.get("keep", 0.4)
    found = [[s - offset, e - offset] for s, e in detect_silence(d / v["sources"][name], min_len=min_len)]
    end = a.end or probe(d / v["sources"]["screen"])["duration"]
    print(json.dumps(keep_ranges([a.start, end], found, min_len, keep)))


def cmd_cut(a):
    d = Path(a.dir)
    cut(load(d / "video.json"), d, a.ids)


def cmd_render(a):
    d = Path(a.dir).resolve()
    v, theme = load(d / "video.json"), read_theme(a.draft)
    need_setup()
    cut(v, d)  # always recut, so an edited blur can never be left out of a render
    total = timeline(v, theme["timing"])[-1]
    make(total[1] + total[2] + 1, d / "out/public/bg.wav", v.get("music", "calm"))
    target = output_path(d, a.draft)
    props = target.with_suffix(".props.json")
    write_json(props, {"video": resolve(v), "theme": theme})
    remotion("render", "src/index.jsx", "video", target, f"--props={props}", f"--public-dir={d / 'out/public'}",
             "--crf=18", "--jpeg-quality=95", "--concurrency=4")
    if not a.draft:
        raw = json.loads((d / "video.json").read_text(encoding="utf-8"))
        raw["themeVersion"] = theme["version"]
        write_json(d / "video.json", raw)
    print(target)


def check_times(v, timing):
    cards, marks, blurs = [], [], []
    for item, start, length in timeline(v, timing):
        if item == "intro":
            cards.append(start + length * 0.75)
        elif item == "outro":
            cards.append(start + length * 0.6)
        elif "part" in item:
            cards.append(start + length * 0.75)
        else:
            for m in item.get("marks", []):
                marks.append(start + m[1] + (0.35 if m[0] == "click" else min(m[2] * 0.6, 1.2)))
            for a, b in item["ranges"]:
                for _, s, e in v.get("blurs", []):
                    lo, hi = max(s, a) + 0.1, min(e, b) - 0.1
                    if lo <= hi:
                        blurs += [output_time(v, lo, timing), output_time(v, hi, timing)]
    round_ = lambda xs: sorted({round(x, 2) for x in xs if x is not None})
    return {"cards": round_(cards), "marks": round_(marks), "blurs": round_(blurs)}


def cmd_check(a):
    d = Path(a.dir).resolve()
    video = output_path(d, a.draft)
    props = video.with_suffix(".props.json")
    if not video.exists() or not props.exists():
        raise SpecError(f"chưa có {video}, chạy render trước")
    timing = json.loads(props.read_text(encoding="utf-8"))["theme"]["timing"]
    for name, times in check_times(load(d / "video.json"), timing).items():
        for old in (d / "out/check").glob(f"{name}_*.jpg"):
            old.unlink()
        for page in grab(video, times, d / "out/check" / f"{name}.jpg", cols=3):
            print(page)
        print(name, times)


def cmd_cutlist(a):
    d = Path(a.dir)
    v = load(d / "video.json")
    clock = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    span = lambda r: f"{clock(r[0])} đến {clock(r[1])}"
    rows, n = [], 0
    for item, _, length in timeline(v, {"intro": 0, "section": 0, "outro": 0}):
        if isinstance(item, str) or "part" in item:
            continue
        n += 1
        rows.append(f"| {n} | {', '.join(map(span, item['ranges']))} | {length:g}s | {item.get('caption', '')} |")
    lines = [f"# Cut list: {v['title']}", "", "Sinh từ `video.json`, đừng sửa tay.", "",
             "| # | Đoạn gốc | Còn | Chú thích trên video |", "|---|---|---|---|", *rows, "", "## Đã bỏ hoặc che", ""]
    lines += [f"- **Cấm đưa vào:** {', '.join(map(span, v.get('banned', []))) or 'không có'}."]
    lines += [f"- **Làm mờ {name}:** {span((s, e))}." for name, s, e in v.get("blurs", [])]
    if v.get("privacyNote"):
        lines.append(f"- **Ghi chú:** {v['privacyNote']}")
    (d / "cut-list.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(d / "cut-list.md")


def sample(public):
    """Stand-in clips and a video that shows every style element."""
    public.mkdir(parents=True, exist_ok=True)
    mock = "color=0xF4F4F8:s=1920x1080:d=8,drawbox=x=300:y=200:w=1320:h=120:color=0x14123A:t=fill,drawbox=x=300:y=420:w=900:h=60:color=gray:t=fill"
    enc = ["-r", 30, "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p"]
    for name in ("s01", "e01"):
        ffmpeg(["-v", "error", "-f", "lavfi", "-i", mock, *enc, public / f"{name}.mp4"])
    ffmpeg(["-v", "error", "-f", "lavfi", "-i", "testsrc2=s=1280x720:d=8", *enc, public / "e01_face.mp4"])
    make(40, public / "bg.wav")
    marks = [["box", 0.5, 4, 300, 420, 900, 60, "Box label"], ["type", 0.5, 4, 560, 760, "Typing label"],
             ["tag", 0.5, 4, 1500, 560, "Tag label"], ["click", 0.8, 1500, 840, "Click label"]]
    return {"type": "walkthrough", "kicker": "Style preview", "title": "How your videos will look", "highlight": ["look"],
            "subtitle": "Cover, section, labels, face frame, ending", "sources": {"screen": "x", "face": "x"},
            "outro": {"title": "Looks right?", "highlight": ["right?"], "lines": ["First ending line", "Second ending line"]},
            "items": [{"part": "A section page", "number": 1, "of": 3},
                      {"id": "s01", "caption": "A walkthrough caption", "duration": 4, "marks": marks},
                      {"id": "e01", "kind": "explain", "caption": "An explain caption", "duration": 4}]}


def cmd_preview(a):
    theme = read_theme(a.draft)
    need_setup()
    work = CACHE / "preview"
    shutil.rmtree(work, ignore_errors=True)
    video = sample(work / "public")
    write_json(work / "props.json", {"video": video, "theme": theme})
    remotion("bundle", "src/index.jsx", f"--out-dir={work / 'bundle'}", f"--public-dir={work / 'public'}")
    t, fps = theme["timing"], theme["fps"]
    walk = t["intro"] + t["section"]
    moments = [t["intro"] * 0.8, t["intro"] + t["section"] * 0.8, walk + 1.15, walk + 6, walk + 8 + t["outro"] * 0.8]
    stills = []
    for i, s in enumerate(moments):
        stills.append(work / f"still{i}.png")
        remotion("still", work / "bundle", "video", stills[-1], f"--frame={int(s * fps)}", f"--props={work / 'props.json'}", "--scale=0.5")
    target = work / ("preview.draft.jpg" if a.draft else "preview.jpg")
    layout = "0_0|960_0|0_540|960_540|0_1080"
    ffmpeg(["-v", "error", *[x for s in stills for x in ("-i", s)], "-filter_complex", f"xstack=inputs=5:layout={layout}:fill=black",
            "-frames:v", 1, "-update", 1, target])
    print(target)


def cmd_promote(a):
    draft, new = read_theme(True), read_theme()["version"] + 1
    draft["version"] = new
    write_json(THEME / "theme.json", draft)
    (THEME / "theme.draft.json").unlink()
    print(f"theme chính giờ là phiên bản {new}. Video còn ở bản cũ:")
    for path in sorted(Path(a.root).rglob("video.json")):
        if "node_modules" in path.parts:
            continue
        try:
            old = json.loads(path.read_text(encoding="utf-8")).get("themeVersion")
        except (ValueError, AttributeError):
            continue
        if isinstance(old, int) and old < new:
            print(f"  {path.parent} (phiên bản {old})")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, folder=True):
        s = sub.add_parser(name)
        if folder:
            s.add_argument("dir")
        s.set_defaults(fn=globals()[f"cmd_{name}"])
        return s

    add("setup", False)
    add("new").add_argument("--type", choices=["walkthrough", "explain"], required=True)
    for name in ("sheets", "silence"):
        s = add(name)
        s.add_argument("--from", dest="start", type=float, default=0)
        s.add_argument("--to", dest="end", type=float)
        if name == "sheets":
            s.add_argument("--step", type=float, default=5)
    add("cut").add_argument("ids", nargs="*")
    for name in ("render", "check"):
        add(name).add_argument("--draft", action="store_true")
    add("preview", False).add_argument("--draft", action="store_true")
    add("cutlist")
    add("promote", False).add_argument("--root", required=True)
    a = p.parse_args(argv)
    try:
        a.fn(a)
    except SpecError as e:
        sys.exit(str(e))


if __name__ == "__main__":
    main()
