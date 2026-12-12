#!/usr/bin/env python3
"""Apply text edits inside <aside> (speaker notes) of slide files, mirror them into the outline, and flag risky changes.

usage: apply_aside_edits.py <slides_dir> <edits.py> [--outline <slide-outline.md>] [--out <dir>]
<slides_dir>: one <id>.html per slide, saved from the live deck right before editing.
<edits.py>:   defines E = {"slide-id": [("old text", "new text"), ...]}; each old text must occur once in that slide's <aside>.
Writes edited slides to --out (default ./out). Outline text that matches exactly once is replaced too; others are listed.
"""
import re, sys, pathlib, argparse

ap = argparse.ArgumentParser()
ap.add_argument("slides"); ap.add_argument("edits")
ap.add_argument("--outline"); ap.add_argument("--out", default="out")
a = ap.parse_args()
ns = {"E": {}}; exec(pathlib.Path(a.edits).read_text(), ns); E = ns["E"]
md = pathlib.Path(a.outline).read_text() if a.outline else None
out = pathlib.Path(a.out); out.mkdir(exist_ok=True)

def sig(t):  # things an edit must not change by accident
    return {"digits": re.findall(r"\d+", t), "quotes": re.findall(r"“[^”]*”", t), "questions": t.count("?"),
            "md files": re.findall(r"[\w-]+\.md", t), "[to confirm]": t.count("[to confirm]")}

for sid, pairs in E.items():
    html = (pathlib.Path(a.slides) / f"{sid}.html").read_text()
    assert html.count("<aside>") == 1, f"{sid}: need exactly one <aside>"
    head, aside = html.split("<aside>"); before = aside
    for old, new in pairs:
        assert aside.count(old) == 1, f"{sid}: old text must occur once: {old[:60]!r}"
        aside = aside.replace(old, new)
        if md is not None:
            flat = lambda s: re.sub(r"<br>", " ", s).strip().replace("&amp;", "&")
            o, n = flat(old), flat(new)
            if md.count(o) == 1: md = md.replace(o, n)
            else: print(f"OUTLINE {sid}: {md.count(o)} matches, edit by hand: {o[:70]}")
    for k, (x, y) in {k: (sig(before)[k], sig(aside)[k]) for k in sig(before)}.items():
        if x != y: print(f"CHECK {sid} {k}: {x} -> {y}")
    (out / f"{sid}.html").write_text(head + "<aside>" + aside)
if md is not None: pathlib.Path(a.outline).write_text(md)
print(len(E), "slides written to", out)
