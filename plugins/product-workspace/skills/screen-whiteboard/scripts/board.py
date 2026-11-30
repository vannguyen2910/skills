#!/usr/bin/env python3
"""Draw screenshots by journey with sticky notes and pins: one HTML file from one JSON.

  python3 board.py notes.json --out work/walkthrough/walkthrough-whiteboard.html

Data format: ../references/board-data.md. Other skills import check() and render().
"""
import argparse, base64, html, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "templates", "whiteboard.html")
EMBED_WIDTH, EMBED_QUALITY, SIZE_WARN_KB = 200, 38, 600  # the Claude preview refuses files above roughly 0.7 MB


def screen_ids(journeys):
    return [f'{j["code"]}-{i:02d}' for j in journeys for i in range(1, len(j["screens"]) + 1)]


def check(d, what="note"):
    """Everything the page needs to draw without crashing. Returns a list of problems."""
    errs = [f'missing "{k}"' for k in ("title", "journeys", "levels", "notes") if not d.get(k) and not (k == "notes" and d.get(k) == [])]
    if errs: return errs
    codes = [j["code"] for j in d["journeys"]]
    if len(set(codes)) != len(codes): errs.append("journey codes must be unique")
    errs += [f'journey code "{c}" must not contain "-"' for c in codes if "-" in c]
    for k, v in d["levels"].items():
        if not (v.get("n") and v.get("c")): errs.append(f'level "{k}" needs a name "n" and a colour "c"')
    screens, seen = set(screen_ids(d["journeys"])), set()
    for f in d["notes"]:
        tag = f'{what} {f.get("n")}'
        if not isinstance(f.get("n"), int): errs.append(f"{tag}: needs a whole number n"); continue
        if f["n"] in seen: errs.append(f"{tag}: duplicate number")
        seen.add(f["n"])
        if str(f.get("level")) not in d["levels"]: errs.append(f'{tag}: unknown level "{f.get("level")}"')
        if f.get("at") not in screens: errs.append(f'{tag}: unknown screen "{f.get("at")}" in "at"')
        if not f.get("t"): errs.append(f"{tag}: missing t")
        if any(len(r) != 2 for r in f.get("rows", [])): errs.append(f"{tag}: each row is [label, text]")
        pins = f.get("pins") or []
        if not pins: errs.append(f"{tag}: needs at least one pin")
        elif f.get("at") in screens and f["at"] not in [p[0] for p in pins]:
            errs.append(f'{tag}: needs a pin on its "at" screen {f["at"]}')
        for s, x, y in pins:
            if s not in screens: errs.append(f'{tag}: unknown pin screen "{s}"')
            if not (0 <= x <= 1 and 0 <= y <= 1): errs.append(f"{tag}: pin {s} x,y must be between 0 and 1")
    return errs


def embed(d, assets_dir):
    if not shutil.which("sips"):
        print("warning: `sips` not found, no fallback images embedded (the board then needs the assets folder to load)")
        return {}
    out, tmp = {}, tempfile.mkdtemp()
    for j in d["journeys"]:
        for file, _ in j["screens"]:
            key = f'{j["dir"]}/{file}.jpg'
            src = os.path.join(assets_dir, key)
            if not os.path.exists(src):
                print(f"warning: missing image {src}")
                continue
            dst = os.path.join(tmp, key.replace("/", "__"))
            subprocess.run(["sips", "--resampleWidth", str(EMBED_WIDTH), "-s", "formatOptions", str(EMBED_QUALITY), src, "--out", dst],
                           check=True, capture_output=True)
            out[key] = "data:image/jpeg;base64," + base64.b64encode(open(dst, "rb").read()).decode()
    shutil.rmtree(tmp, ignore_errors=True)
    return out


def image_sizes(d, assets_dir):
    """Pixel size of each screenshot in a journey marked "device": "desktop", so the board keeps its real ratio."""
    out = {}
    for j in d["journeys"]:
        if j.get("device") != "desktop" or not shutil.which("sips"): continue
        for file, _ in j["screens"]:
            key = f'{j["dir"]}/{file}.jpg'
            src = os.path.join(assets_dir, key)
            if not os.path.exists(src): continue
            r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", src], capture_output=True, text=True).stdout
            nums = [int(w) for w in r.split() if w.isdigit()]
            if len(nums) == 2: out[key] = nums
    return out


def js(obj):  # safe inside <script>
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def render(d, out, assets_dir=None, no_embed=False):
    """Write the board. Call check() first. Returns (size in KB, number of embedded images)."""
    folder = os.path.dirname(os.path.abspath(out))
    os.makedirs(folder, exist_ok=True)
    assets = assets_dir or os.path.join(folder, d.get("assetsBase", "../assets/"))
    imgs = {} if no_embed else embed(d, assets)
    d = dict(d, sizes=image_sizes(d, assets))
    t = open(TEMPLATE, encoding="utf-8").read()
    title = d.get("pageTitle") or d["title"] + " whiteboard"
    t = t.replace("__TITLE__", html.escape(title)).replace("__DATA__", js(d)).replace("__IMGS__", js(imgs))
    open(out, "w", encoding="utf-8").write(t)
    return os.path.getsize(out) // 1024, len(imgs)


def size_warning(kb):
    if kb > SIZE_WARN_KB: print(f"warning: above {SIZE_WARN_KB} KB, the Claude preview pane may refuse to open it (a normal browser is fine)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data")
    ap.add_argument("--out", required=True, help="HTML file to write")
    ap.add_argument("--assets-dir", help="folder of screenshots (default: assetsBase seen from the output folder)")
    ap.add_argument("--no-embed", action="store_true")
    a = ap.parse_args()
    d = json.load(open(a.data, encoding="utf-8"))
    errs = check(d)
    if errs: sys.exit("Fix these first:\n- " + "\n- ".join(errs))
    kb, n = render(d, a.out, a.assets_dir, a.no_embed)
    print(f'wrote {a.out} ({kb} KB, {len(d["notes"])} notes, {n} embedded images)')
    size_warning(kb)


if __name__ == "__main__":
    main()
