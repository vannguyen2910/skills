#!/usr/bin/env python3
"""Save the deck files read in this session to disk, byte for byte, checked against the listed sha256.

usage: save_slides.py <slug> <out_dir> [--transcript <session.jsonl>]
First call list_files on the deck, then read_file on project/deck.json and every slide (one path per call).
Default transcript: the newest session file under ~/.claude/projects that mentions the slug.
Writes <out_dir>/deck.json and <out_dir>/slides/<id>.html. Files not read yet, or read before
someone changed them, are listed and the exit code is 1: read those again and rerun.
"""
import argparse, hashlib, json, pathlib, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("slug"); ap.add_argument("out"); ap.add_argument("--transcript")
a = ap.parse_args()
if a.transcript: src = pathlib.Path(a.transcript)
else:
    found = sorted((pathlib.Path.home() / ".claude/projects").glob("*/*.jsonl"), key=lambda p: -p.stat().st_mtime)
    src = next((p for p in found if a.slug in p.read_text(encoding="utf-8", errors="ignore")), None)
    if not src: sys.exit(f"no transcript mentions {a.slug}")

def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for v in x.values(): yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)

listing, texts = None, {}
for line in src.open(encoding="utf-8"):
    if "untrusted-document-" not in line: continue
    for s in strings(json.loads(line)):
        if '"files":[' in s and f'"slug":"{a.slug}"' in s:
            files = {m[1]: m[2] for m in re.finditer(r'>(project/(?:deck\.json|slides/[\w-]+\.html))</untrusted-[^"]*"[^}]*?"sha256":"(\w+)"', s)}
            if files: listing = files  # the last listing wins
        for m in re.finditer(r"<(untrusted-document-\w+)>(.*?)</\1>", s, re.S):
            for t in {m[2], m[2].strip("\n"), m[2].strip("\n") + "\n"}:  # the tag may add or drop a newline
                texts[hashlib.sha256(t.encode()).hexdigest()] = t
if not listing: sys.exit(f"no list_files result for {a.slug} in {src}")
out = pathlib.Path(a.out); (out / "slides").mkdir(parents=True, exist_ok=True)
bad = [p for p, h in listing.items() if h not in texts]
for p, h in listing.items():
    if h in texts: (out / p.removeprefix("project/")).write_bytes(texts[h].encode())
print(f"{len(listing) - len(bad)}/{len(listing)} files saved to {out} from {src.name}")
if bad: sys.exit("not read, or changed since: " + ", ".join(bad))
