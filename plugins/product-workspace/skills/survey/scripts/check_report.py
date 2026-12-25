#!/usr/bin/env python3
"""Check a survey report: every % has an n, the report states its exclusions and weighting, status is not verified.

    python3 check_report.py work/survey/report.md [--require "100 rows" --require "S017"]
    python3 check_report.py work/survey/report.md --findings survey.json   # also the findings format

A line with a % passes if it also holds "n = 87" or "of 87". A table row passes if its table header has an
"n" column or the bold caption above it holds "n = ...". Default required words: excluded, unweighted.

--findings (references/findings-format.md): the numbered "## " sections before "## N Conclusion" are findings. Each
needs a count with its n, a figure with alt text and a file, a caption, a quote with its ID, a design lead marked
`inferred` and a caveat. Every quote must be verbatim in one open answer of that ID ("free" and _TEXT columns), and
every figure listed under "charts" in survey.json must be used.
"""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import counts

PARTS = (("count such as 57 of 105", r"\b\d+ of \d+\b"), ("figure with alt text", r"^!\[[^\]]+\]\([^)]+\)"),
         ("caption **Figure N. Takeaway.**", r"^\*\*Figure \d+\. [^*]+\*\*"),
         ("quote with ID", r'^> ["\u201c].*["\u201d] \(S\d+'),
         ("design lead marked `inferred`", r"^\*\*What it means for the design:\*\*.*`inferred"),
         ("caveat", r"^\*\*Keep in mind:\*\* *\S"))


def check(text, require=("excluded", "unweighted")):
    body = text.split("---", 2)[2] if text.startswith("---") else text
    lines, caption, header, bad = body.split("\n"), "", "", []
    for i, line in enumerate(lines):
        if line.startswith("**Table") or line.startswith("**Q"):
            caption, header = line, ""
        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
            header = line
            continue
        if "%" not in line or line.startswith(">"):
            continue
        if line.startswith("|"):
            ok = re.search(r"\| n \|", header) or re.search(r"n = \d+", caption)
        else:
            ok = re.search(r"n = \d+|\bof \d+\b", line)
        if not ok:
            bad.append((i + 1, line[:90]))
    missing = [t for t in require if t not in body]
    if re.search(r'status:\s*"verified"', text):
        bad.append((0, 'status "verified": only the owner sets it'))
    return bad, missing


def check_findings(text, rows, cfg, folder="."):
    """Problems with the findings format, as a list of texts."""
    body = text.split("---", 2)[2] if text.startswith("---") else text
    bad, found = [], []
    for sec in re.findall(r"^## \d+ .*?(?=^## |\Z)", body, re.M | re.S):
        if re.match(r"## \d+ Conclusion", sec):
            break
        found.append(sec)
    else:
        bad.append('no "## N Conclusion" section, so I cannot tell where the findings end')
    if not found:
        bad.append("no numbered finding before the conclusion")
    for sec in found:
        bad += ["%s: no %s" % (sec.split("\n")[0][:60], part) for part, rule in PARTS if not re.search(rule, sec, re.M)]
    said = {r["ResponseId"]: [" ".join(v.split()) for c, v in r.items() if c in cfg.get("free", ()) or c.endswith("_TEXT")]
            for r in rows}
    for ln in re.findall(r'^> ["\u201c].*', body, re.M):
        m = re.match(r'> ["\u201c](.*)["\u201d] \((S\d+)', ln)
        if not m:
            bad.append("quote without an ID: " + ln[:50])
        elif not m[1].strip() or not any(" ".join(m[1].split()) in v for v in said.get(m[2], ())):
            bad.append("quote is not verbatim under " + m[2])
    for path in re.findall(r"^!\[[^\]]*\]\(([^)]+)\)", body, re.M):
        if not os.path.exists(os.path.join(folder, path)):
            bad.append("figure file missing: " + path)
    bad += ["figure not used in the report: " + c["file"] for c in cfg.get("charts", ()) if "/%s)" % c["file"] not in body]
    return bad


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--require", action="append")
    ap.add_argument("--findings", metavar="SURVEY_JSON", help="also check the findings format and its quotes")
    a = ap.parse_args()
    text = open(a.report, encoding="utf-8").read()
    bad, missing = check(text, a.require or ("excluded", "unweighted"))
    if a.findings:
        cfg = json.load(open(a.findings, encoding="utf-8"))
        missing += check_findings(text, counts.load(cfg), cfg, os.path.dirname(a.report))
    if bad or missing:
        print("REPORT CHECK FAILED", bad[:10], "missing:", missing)
        sys.exit(1)
    print("report ok")
