#!/usr/bin/env python3
"""Compare a slide outline with the live deck, and optionally bring the outline in line with it.

usage: sync_outline.py <project_dir> <slide-outline.md> [--write]
<project_dir>: deck.json and slides/<id>.html, saved from the live deck right before running.

Without --write nothing is changed; the report lists NEW, GONE, MOVED, NOTES, TEXT and MATCH lines.
With --write: orders the slide blocks like the deck, numbers them (`- Slide: 3 (`id`)`), copies the deck's
speaker notes, adds a stub for new slides, and moves gone slides under "Không có trong deck hiện tại".
On-slide text is only reported (TEXT): edit those by hand, the outline describes slides in its own words.
"""
import argparse, difflib, html, json, pathlib, re, sys

GONE = "Không có trong deck hiện tại"
GONE_HEAD = re.compile(r"^## .*(Không có trong deck|Not in the (current|built) deck)", re.M)
SLIDE = re.compile(r"^- Slide: .*\(`([\w-]+)`\).*\n", re.M)
NOTES = re.compile(r"^- Speaker notes:.*\n(?:(?!- |### |## |---$).*\n)*", re.M)
STATUS = f"- Status: {GONE}, giữ ở đây để dùng lại.\n"

def words(s): return re.findall(r"\w+", s.lower())

def clean(s): return " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).split())

def read_slide(path):
    raw = path.read_text(encoding="utf-8")
    asides = re.findall(r"<aside[^>]*>(.*?)</aside>", raw, re.S)
    body = re.sub(r"<aside.*?</aside>|<!--.*?-->|<style.*?</style>", "", raw, flags=re.S)
    body = re.sub(r"<(x-icon|\w+(?= [^>]*[Mm]aterial[ -][Ss]ymbols))\b[^>]*>[a-z0-9_]*</\1>", "", body)
    extra = " ".join(html.unescape(v) for v in re.findall(r'(?:alt|aria-label|href)="([^"]*)"', body))
    parts = re.split(r"</?(?:p|h\d|div|li|section|ul|ol|t[dhr]|table|x-\w+)\b[^>]*>", re.sub(r"<br\s*/?>", " ", body))
    notes = [clean(l) for l in re.split(r"<br\s*/?>|</?(?:p|li|div)\b[^>]*>|\n", "\n".join(asides))]
    return [t for t in map(clean, parts) if t], [l for l in notes if l], extra

def notes_md(lines):
    return "- Speaker notes:\n" + "".join(f"  {l if re.match(r'(- |[0-9]+[.] )', l) else '- ' + l}\n" for l in lines)

def plain(lines):
    """Notes as words, to compare content. Ignores list markers, spacing, and that older outlines
    write the class question as "> ..." instead of "Câu hỏi cho lớp: ..."; keeps bold and punctuation."""
    out = []
    for l in lines:
        t = re.sub(r"^\s*(?:[->]\s*|\d+[.]\s+)*", "", l).strip()
        q = re.sub(r"^Câu hỏi cho lớp:\s*", "", t)
        out += (q[:1].lower() + q[1:] if q != t or l.lstrip().startswith(">") else t).split()
    return out

def note_lines(block):
    m = NOTES.search(block)
    return m[0].split("\n")[1:] if m else []

def split_blocks(text):
    """[(heading text before the block, block)], rest after the last block."""
    out, lead = [], ""
    for part in re.split(r"^(?=### )", text, flags=re.M):
        if not part.startswith("### "): lead += part; continue
        m = re.search(r"^(?:---[ \t]*\n|## )", part, re.M)
        cut = m.start() if m else len(part)
        out.append((lead, part[:cut].rstrip() + "\n"))
        lead = re.sub(r"\A---[ \t]*\n", "", part[cut:]).strip("\n")
        lead = lead + "\n\n" if lead else ""
    return out, lead

def score(slide, notes, block):
    t = re.search(r"^- Title: (.*)$", block, re.M)
    title = words((t[1] if t else block.split("\n")[0]).replace("\\n", " "))
    a, b = set(words(" ".join(slide))), set(words(NOTES.sub("", block).replace("\\n", " ")))
    body = len(a & b) / (len(a) or 1)
    head = difflib.SequenceMatcher(None, title, words(" ".join(slide))[:len(title) + 6]).ratio()
    x, y = set(words(" ".join(notes))), set(words(" ".join(note_lines(block))))
    return max(0.75 * body + 0.25 * head, len(x & y) / (len(x | y) or 1))  # notes: image slides have no text

def match(order, slides, blocks):
    """{slide id: block index}: by id where the outline has one, the rest by content, best pair first."""
    got = {}
    for n, (_, b) in enumerate(blocks):
        m = SLIDE.search(b)
        if m and m[1] in slides and m[1] not in got: got[m[1]] = n
    named = {n for n, (_, b) in enumerate(blocks) if SLIDE.search(b)}
    pairs = sorted(((score(*slides[i][:2], blocks[n][1]), i, n) for i in order if i not in got
                    for n in range(len(blocks)) if n not in named), reverse=True)
    used = set(got.values())
    for s, i, n in pairs:
        if s < 0.6: break
        if i in got or n in used: continue
        got[i] = n; used.add(n)
        if s < 0.8: print(f"MATCH {i}: guessed {title_of(blocks[n][1])!r} ({s:.2f}), check it")
    return got

def title_of(b): return b.split("\n")[0][4:]

def stub(i, slide):
    rows = "".join(f"  - {t}\n" for t in slide)
    return f"### NEW · {i}\n- On-slide:\n{rows}- 🎨 Visual hint: [to confirm]\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project"); ap.add_argument("outline"); ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    d, md = pathlib.Path(a.project), pathlib.Path(a.outline)
    order = json.loads((d / "deck.json").read_text(encoding="utf-8"))["order"]
    missing = [i for i in order if not (d / "slides" / f"{i}.html").exists()]
    if missing: sys.exit(f"missing slide files, nothing written: {', '.join(missing)}")
    slides = {i: read_slide(d / "slides" / f"{i}.html") for i in order}

    text = md.read_text(encoding="utf-8")
    g = GONE_HEAD.search(text)
    live, archive = (text[:g.start()], text[g.start():]) if g else (text, "")
    blocks, tail = split_blocks(live)
    got = match(order, slides, blocks)

    gone = [n for n in range(len(blocks)) if n not in got.values()]
    for n in gone: print("GONE", title_of(blocks[n][1]))
    seen = [got[i] for i in order if i in got]
    for op, x1, x2, _, _ in difflib.SequenceMatcher(None, sorted(seen), seen, autojunk=False).get_opcodes():
        for n in sorted(seen)[x1:x2] if op != "equal" else []: print("MOVED", title_of(blocks[n][1]))

    out = []  # (lead, block)
    for num, i in enumerate(order, 1):
        text_on, notes, extra = slides[i]
        if i in got:
            lead, b = blocks[got[i]]
            old = NOTES.search(b)
            if notes and plain(notes) != plain(note_lines(b)):
                print("NOTES", i)
                b = NOTES.sub(lambda _: notes_md(notes), b, count=1) if old else b + notes_md(notes)
            elif not notes and plain(note_lines(b)): print("NOTES", i, "deck has none, outline's kept")
            have = set(words(NOTES.sub("", b).replace("\\n", " ")))
            for t in text_on:
                if set(words(t)) - have: print(f"TEXT {i} deck only: {t}")
            shown = set(words(" ".join(text_on) + " " + extra)) | {"ảnh", "link"}
            on = re.search(r"^- On-slide:.*\n((?:[ \t]+.*\n)*)", b, re.M)
            for t in (on[1].splitlines() if on else []):
                if set(words(t)) - shown: print(f"TEXT {i} outline only: {t.strip()}")
        else:
            print("NEW", i, "|", " / ".join(text_on)[:90])
            lead, b = "", stub(i, text_on) + (notes_md(notes) if notes else "")
        b = SLIDE.sub("", b)
        head, rest = b.split("\n", 1)
        out.append((lead, f"{head}\n- Slide: {num} (`{i}`)\n{rest}"))
    print(f"deck {len(order)} slides, outline {len(blocks)}, matched {len(got)}")
    if not a.write: return

    # a section heading in front of a gone block belongs to the next slide that stays
    for n in gone:
        lead = blocks[n][0]
        if not lead.strip(): continue
        nxt = next((k for k in range(n + 1, len(blocks)) if k in got.values()), None)
        if nxt is None: tail = lead + tail; continue
        at = order.index(next(i for i, k in got.items() if k == nxt))
        out[at] = (lead + out[at][0], out[at][1])
    new = "---\n\n".join(f"{lead}{b}\n" for lead, b in out) + ("---\n\n" if tail or archive or gone or live.rstrip().endswith("---") else "") + tail
    if gone:
        archive = archive or f"## {GONE}\n\n"
        archive = archive.rstrip("\n") + "\n\n"
        for n in gone:
            head, rest = SLIDE.sub("", blocks[n][1]).split("\n", 1)
            archive += f"{head}\n{STATUS}{rest}\n---\n\n"
    md.write_text((new + archive).rstrip("\n") + "\n", encoding="utf-8")
    print("written:", md)

if __name__ == "__main__":
    main()
