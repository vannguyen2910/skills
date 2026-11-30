#!/usr/bin/env python3
"""Build the heuristic-evaluation whiteboard (one HTML file) from a findings JSON.

Usage:
  python3 build_whiteboard.py findings.json --out-dir work/heuristic-evaluation [--assets-dir work/assets] [--no-embed]

Checks the JSON and draws it with the screen-whiteboard skill (which embeds small fallback copies of the
screenshots, needs macOS `sips`), writes
<out-dir>/heuristic-whiteboard.html. The folder is work/heuristic-evaluation/, which also holds index.md (the findings document) and findings.json.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# the drawing belongs to the screen-whiteboard skill next to this one; this script adds the heuristic rules
sys.path.insert(0, os.path.join(HERE, "..", "..", "screen-whiteboard", "scripts"))
import board  # noqa: E402

PRI = {"P1": "Visibility of system status", "P2": "Match between system and the real world", "P3": "User control and freedom",
       "P4": "Consistency and standards", "P5": "Error prevention", "P6": "Recognition rather than recall",
       "P7": "Flexibility and efficiency of use", "P8": "Aesthetic and minimalist design",
       "P9": "Help users recognise, diagnose and recover from errors", "P10": "Help and documentation"}
PRINCIPLES = set(PRI)
SEV = {"0": {"n": "Not a problem", "c": "#E4E4DE"}, "1": {"n": "Cosmetic", "c": "#FFE27A"}, "2": {"n": "Minor", "c": "#FFB35C"},
       "3": {"n": "Major", "c": "#FF7F73"}, "4": {"n": "Catastrophe", "c": "#E5484D"}}


def to_board(d):
    """The findings JSON in the shape the shared board draws."""
    count = f'Heuristic evaluation · {len(d["findings"])} findings · Nielsen’s 10 heuristics'
    notes = [{"n": f["n"], "level": f["sev"], "at": f["at"], "t": f["t"], "pins": f["pins"],
              "rows": [["Where on the screen", f["where"]], ["What the user sees", f["sees"]], ["Principle", "; ".join(PRI[c] for c in f["pr"])]]}
             for f in d["findings"]]
    return {"title": d["title"], "pageTitle": d["title"] + " heuristic whiteboard",
            "subtitle": (d["subtitle"] + " · " if d.get("subtitle") else "") + count,
            "assetsBase": d.get("assetsBase", "../assets/"), "journeys": d["journeys"],
            "levels": SEV, "levelWord": "Severity", "tag": "UX-", "notes": notes}


def check(d):
    errs = []
    for f in d["findings"]:
        tag = f'finding {f.get("n")}'
        if f.get("sev") not in (0, 1, 2, 3, 4): errs.append(f"{tag}: severity must be 0 to 4")
        for c in f.get("pr", []):
            if c not in PRINCIPLES: errs.append(f"{tag}: unknown principle {c} (use P1 to P10)")
        for k in ("t", "where", "sees"):
            if not f.get(k): errs.append(f"{tag}: missing {k}")
        for k in ("n", "at", "pr", "pins"):
            if k not in f: errs.append(f"{tag}: missing {k}")
    if errs: return errs  # fix the heuristic fields first: the board shape is built from them
    return board.check(to_board(d), what="finding")


def check_md(d, md_path):
    """Compare the finding rows of the markdown (tag, principle names, severity) with the JSON."""
    rows = {}
    for line in open(md_path, encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 7 and re.fullmatch(r"UX-\d+", c[0]):
            rows[int(c[0][3:])] = (c[4], c[5])
    errs = []
    want = {f["n"]: f for f in d["findings"]}
    for n in sorted(set(rows) | set(want)):
        tag = f"UX-{n:02d}"
        if n not in rows: errs.append(f"{tag} is in the JSON but not in the markdown"); continue
        if n not in want: errs.append(f"{tag} is in the markdown but not in the JSON"); continue
        names, sev = rows[n]
        if sev != str(want[n]["sev"]): errs.append(f"{tag}: severity is {sev} in the markdown but {want[n]['sev']} in the JSON")
        json_names = "; ".join(PRI[c] for c in want[n]["pr"])
        if names != json_names: errs.append(f'{tag}: principle is "{names}" in the markdown but "{json_names}" in the JSON')
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--assets-dir")
    ap.add_argument("--no-embed", action="store_true")
    ap.add_argument("--check-md", help="markdown file to compare with the JSON (default: <out-dir>/index.md if it exists)")
    ap.add_argument("--no-check", action="store_true", help="skip the markdown comparison")
    a = ap.parse_args()
    d = json.load(open(a.data, encoding="utf-8"))
    errs = check(d)
    if errs:
        print("Fix these first:\n- " + "\n- ".join(errs)); sys.exit(1)
    md = a.check_md or os.path.join(a.out_dir, "index.md")
    drift = [] if a.no_check or not os.path.exists(md) else check_md(d, md)
    os.makedirs(a.out_dir, exist_ok=True)
    assets = a.assets_dir or os.path.join(a.out_dir, "..", "assets")
    out = os.path.join(a.out_dir, "heuristic-whiteboard.html")
    kb, n = board.render(to_board(d), out, assets, a.no_embed)
    print(f"wrote {out} ({kb} KB, {len(d['findings'])} findings, {n} embedded images)")
    board.size_warning(kb)
    if drift:
        print(f"\nThe markdown ({os.path.normpath(md)}) and the JSON disagree. Update both so they match, then rebuild:\n- " + "\n- ".join(drift))
        sys.exit(2)
    if os.path.exists(md) and not a.no_check: print("markdown and JSON agree")


if __name__ == "__main__":
    main()
