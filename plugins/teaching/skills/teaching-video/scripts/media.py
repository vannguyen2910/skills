"""ffmpeg and ffprobe: cut, blur, silence, contact sheets."""
import json, re, subprocess, tempfile
from pathlib import Path

from spec import SpecError, blur_windows, clips, duration, validate

FIT = "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1"
ENC = ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p"]
FONT = {"0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111",
        "4": "101101111001001", "5": "111100111001111", "6": "111100111101111", "7": "111001001001001",
        "8": "111101111101111", "9": "111101111001111", ":": "000010000010000", ".": "000000000000010"}


def ffmpeg(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-y", *map(str, args)], capture_output=True, text=True)
    if r.returncode:
        raise SpecError("ffmpeg lỗi: " + r.stderr.strip()[-600:])
    return r.stderr


def probe(path):
    if not Path(path).exists():
        raise SpecError(f"không tìm thấy file {path}")
    r = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
                       capture_output=True, text=True)
    if r.returncode:
        raise SpecError(f"không đọc được {path}")
    d = json.loads(r.stdout)
    pic = next((s for s in d["streams"] if s["codec_type"] == "video"), {})
    return {"duration": float(d["format"]["duration"]), "width": pic.get("width"), "height": pic.get("height"),
            "has_audio": any(s["codec_type"] == "audio" for s in d["streams"])}


def audio_source(v):
    return v.get("audioFrom") or ("face" if "face" in v["sources"] else "screen")


def _check_sources(v, vdir, items):
    info = {k: probe(vdir / p) for k, p in v["sources"].items()}
    offset = v.get("faceOffset", 0)
    for item in items:
        for a, b in item["ranges"]:
            if b > info["screen"]["duration"] + 0.05:
                raise SpecError(f"{item['id']}: khoảng [{a}, {b}] dài hơn file screen ({info['screen']['duration']:.1f}s)")
            if "face" in info and (a + offset < 0 or b + offset > info["face"]["duration"] + 0.05):
                raise SpecError(f"{item['id']}: file face dài {info['face']['duration']:.1f}s, không đủ cho khoảng "
                                f"[{a + offset:g}, {b + offset:g}] sau faceOffset {offset}")
    if v["type"] == "explain" and not info[audio_source(v)]["has_audio"]:
        raise SpecError(f"file '{audio_source(v)}' không có tiếng, đổi audioFrom")


def _cut_screen(v, vdir, item, out):
    ranges, explain = item["ranges"], v["type"] == "explain"
    args, chains, labels, n = ["-v", "error"], [], [], 0
    for i, (a, b) in enumerate(ranges):
        args += ["-ss", a, "-t", b - a, "-i", vdir / v["sources"]["screen"]]
        chains.append(f"[{i}:v]{FIT},fps=30[f{i}]")
        cur = f"f{i}"
        for (x0, y0, x1, y1), s, e in blur_windows(v, [a, b]):
            n += 1
            chains.append(f"[{cur}]split[m{n}][c{n}];[c{n}]crop={x1 - x0}:{y1 - y0}:{x0}:{y0},gblur=sigma=14:steps=3[k{n}];"
                          f"[m{n}][k{n}]overlay={x0}:{y0}:enable='between(t,{s},{e})'[o{n}]")
            cur = f"o{n}"
        labels.append(cur)
    speed = 1 if explain else duration(item) / sum(b - a for a, b in ranges)
    chains.append("".join(f"[{l}]" for l in labels) + f"concat=n={len(ranges)}:v=1:a=0,setpts=PTS*{speed},fps=30[v]")
    maps = ["-map", "[v]"]
    if explain:
        src = audio_source(v)
        offset = v.get("faceOffset", 0) if src == "face" else 0
        for j, (a, b) in enumerate(ranges):
            args += ["-ss", a + offset, "-t", b - a, "-i", vdir / v["sources"][src]]
            chains.append(f"[{len(ranges) + j}:a]aresample=48000,asetpts=PTS-STARTPTS[a{j}]")
        chains.append("".join(f"[a{j}]" for j in range(len(ranges))) + f"concat=n={len(ranges)}:v=0:a=1[a]")
        maps += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    ffmpeg(args + ["-filter_complex", ";".join(chains), *maps, "-t", duration(item), *ENC, out])


def _cut_face(v, vdir, item, out):
    ranges, offset = item["ranges"], v.get("faceOffset", 0)
    args, chains = ["-v", "error"], []
    for i, (a, b) in enumerate(ranges):
        args += ["-ss", a + offset, "-t", b - a, "-i", vdir / v["sources"]["face"]]
        chains.append(f"[{i}:v]scale=-2:720,fps=30,setsar=1[f{i}]")
    chains.append("".join(f"[f{i}]" for i in range(len(ranges))) + f"concat=n={len(ranges)}:v=1:a=0[v]")
    ffmpeg(args + ["-filter_complex", ";".join(chains), "-map", "[v]", "-t", duration(item), *ENC, out])


def cut(v, vdir, only=()):
    validate(v)
    vdir = Path(vdir)
    items = [i for i in clips(v) if not only or i["id"] in only]
    unknown = set(only) - {i["id"] for i in items}
    if unknown:
        raise SpecError(f"không có đoạn {sorted(unknown)}")
    _check_sources(v, vdir, items)
    public = vdir / "out/public"
    public.mkdir(parents=True, exist_ok=True)
    done = {}
    for item in items:
        _cut_screen(v, vdir, item, public / f"{item['id']}.mp4")
        if v["type"] == "explain" and "face" in v["sources"]:
            _cut_face(v, vdir, item, public / f"{item['id']}_face.mp4")
        done[item["id"]] = duration(item)
        print(item["id"], f"{done[item['id']]:g}s", flush=True)
    return done


def detect_silence(path, noise_db=-35, min_len=1.5):
    log = ffmpeg(["-nostats", "-i", path, "-vn", "-af", f"silencedetect=noise={noise_db}dB:d={min_len}", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", log)]
    if len(ends) < len(starts):
        ends.append(probe(path)["duration"])
    return [[max(s, 0), e] for s, e in zip(starts, ends)]


def _label(text, x=6, y=6, px=5):
    boxes = [f"drawbox=x={x - 4}:y={y - 4}:w={len(text) * 4 * px + 6}:h={5 * px + 8}:color=black@0.8:t=fill"]
    for i, ch in enumerate(text):
        for j, bit in enumerate(FONT[ch]):
            if bit == "1":
                boxes.append(f"drawbox=x={x + i * 4 * px + j % 3 * px}:y={y + j // 3 * px}:w={px}:h={px}:color=yellow:t=fill")
    return ",".join(boxes)


def _clock(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def grab(video, times, out_jpg, cols=3, rows=4, grid=False):
    """Contact sheets of the frames at `times`, each tile 640x360 with its time burned in."""
    out_jpg = Path(out_jpg)
    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    pages, per = [], cols * rows
    with tempfile.TemporaryDirectory() as tmp:
        for p in range(0, len(times), per):
            tiles = []
            for k, t in enumerate(times[p:p + per]):
                tile = Path(tmp) / f"{p + k:05d}.png"
                vf = [FIT, "scale=640:360"]
                if grid:  # a line every 240 source pixels
                    vf.append("drawgrid=w=80:h=80:t=1:color=magenta@0.45")
                vf += [_label(_clock(t)), "pad=644:364:2:2:red"]
                ffmpeg(["-v", "error", "-ss", t, "-i", video, "-frames:v", 1, "-vf", ",".join(vf), tile])
                if tile.exists():
                    tiles.append(tile)
            if not tiles:
                continue
            page = out_jpg.with_name(f"{out_jpg.stem}_{p // per:02d}.jpg")
            args = ["-v", "error"] + [a for t in tiles for a in ("-i", t)]
            if len(tiles) > 1:
                layout = "|".join(f"{i % cols * 644}_{i // cols * 364}" for i in range(len(tiles)))
                args += ["-filter_complex", f"xstack=inputs={len(tiles)}:layout={layout}:fill=black"]
            ffmpeg(args + ["-frames:v", 1, "-update", 1, page])
            pages.append(page)
    return pages


def sheets(src, out_dir, start, end, step):
    end = min(end, probe(src)["duration"] - 0.05)
    times = []
    t = start
    while t < end:
        times.append(round(t, 2))
        t += step
    return grab(src, times, Path(out_dir) / f"sheet_{int(start)}.jpg", grid=True)
