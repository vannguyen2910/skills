"""video.json: load, validate and time maths. No ffmpeg here."""
import copy, json
from pathlib import Path

MARK_LEN = {"click": 5, "type": 6, "tag": 6, "box": 8}  # items in each mark form
CORNERS = {"br", "bl", "tr", "tl", "none"}


class SpecError(Exception):
    pass


def load(path):
    try:
        v = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SpecError(f"{path}: không tìm thấy")
    except json.JSONDecodeError as e:
        raise SpecError(f"{path}: JSON sai ở dòng {e.lineno}: {e.msg}")
    validate(v)
    return v


def duration(item):
    return item["out"] if "out" in item else sum(b - a for a, b in item["ranges"])


def clips(v):
    return [i for i in v["items"] if "part" not in i]


def validate(v):
    for key in ("type", "title", "outro", "sources", "items"):
        if key not in v:
            raise SpecError(f"video.json thiếu trường '{key}'")
    if v["type"] not in ("walkthrough", "explain"):
        raise SpecError("type phải là walkthrough hoặc explain")
    if "screen" not in v["sources"]:
        raise SpecError("sources thiếu 'screen'")
    blurs, banned = v.get("blurs", []), v.get("banned", [])
    if not blurs and not banned and not v.get("privacyNote", "").strip():
        raise SpecError("blurs và banned đều trống: ghi lý do vào privacyNote")
    regions = v.get("blurRegions", {})
    for name, box in regions.items():
        x0, y0, x1, y1 = box
        if not (0 <= x0 < x1 <= 1920 and 0 <= y0 < y1 <= 1080):
            raise SpecError(f"blurRegions.{name}: khung {box} nằm ngoài 1920x1080")
    for name, s, e in blurs:
        if name not in regions:
            raise SpecError(f"blurs: không có vùng '{name}' trong blurRegions")
        if e <= s:
            raise SpecError(f"blurs: '{name}' có giờ kết thúc không sau giờ bắt đầu")
    seen = set()
    for item in v["items"]:
        if "part" in item:
            continue
        i = item.get("id")
        if not i or i in seen:
            raise SpecError(f"đoạn thiếu id hoặc trùng id: {i}")
        seen.add(i)
        if not item.get("ranges"):
            raise SpecError(f"{i}: thiếu ranges")
        for a, b in item["ranges"]:
            if a < 0 or b <= a:
                raise SpecError(f"{i}: khoảng [{a}, {b}] không hợp lệ")
            for x, y in banned:
                if a < y and b > x:
                    raise SpecError(f"{i}: khoảng [{a}, {b}] chạm khoảng cấm [{x}, {y}]")
        if v["type"] == "walkthrough" and not item.get("out", 0) > 0:
            raise SpecError(f"{i}: dạng walkthrough cần 'out'")
        if v["type"] == "explain" and "out" in item:
            raise SpecError(f"{i}: dạng explain không đổi tốc độ, bỏ 'out'")
        if item.get("face") is not None and item["face"] not in CORNERS:
            raise SpecError(f"{i}: face phải là một trong {sorted(CORNERS)}")
        d = duration(item)
        for z in item.get("zoom", []):
            if len(z) != 5 or not 0 <= z[0] < z[1] <= d or z[2] < 1:
                raise SpecError(f"{i}: zoom {z} sai hoặc vượt quá {d:g}s của đoạn")
        for m in item.get("marks", []):
            if not m or MARK_LEN.get(m[0]) != len(m) or not 0 <= m[1] < d:
                raise SpecError(f"{i}: nhãn {m} sai hoặc vượt quá {d:g}s của đoạn")


def resolve(v):
    """Copy of the video with part numbers and clip durations filled in."""
    out = copy.deepcopy(v)
    total, n = sum("part" in i for i in out["items"]), 0
    for item in out["items"]:
        if "part" in item:
            n += 1
            item.update(number=n, of=total)
        else:
            item["duration"] = duration(item)
    return out


def blur_windows(v, rng):
    a, b = rng
    return [(v["blurRegions"][name], max(s, a) - a, min(e, b) - a)
            for name, s, e in v.get("blurs", []) if e > a and s < b]


def timeline(v, timing):
    """[(item or card name, start, length)] of the final video, in seconds."""
    rows, t = [("intro", 0, timing["intro"])], timing["intro"]
    for item in v["items"]:
        length = timing["section"] if "part" in item else duration(item)
        rows.append((item, t, length))
        t += length
    rows.append(("outro", t, timing["outro"]))
    return rows


def output_time(v, source_t, timing):
    for item, start, length in timeline(v, timing):
        if isinstance(item, str) or "part" in item:
            continue
        total, passed = sum(b - a for a, b in item["ranges"]), 0
        for a, b in item["ranges"]:
            if a <= source_t <= b:
                return start + (passed + source_t - a) * length / total
            passed += b - a
    return None


def keep_ranges(span, silences, min_len=1.5, keep=0.4):
    start, end = span
    out, cur = [], start
    for s, e in silences:
        s, e = max(s, start), min(e, end)
        if e - s <= min_len:
            continue
        stop = s + keep / 2
        if stop > cur:
            out.append([round(cur, 3), round(stop, 3)])
        cur = e - keep / 2
    if end > cur:
        out.append([round(cur, 3), round(end, 3)])
    return out
