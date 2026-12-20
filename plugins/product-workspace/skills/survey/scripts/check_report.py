#!/usr/bin/env python3
"""Check a survey report: every % has an n, the report states its exclusions and weighting, status is not verified.

    python3 check_report.py work/survey/report.md [--require "100 rows" --require "S017"]

A line with a % passes if it also holds "n = 87" or "of 87". A table row passes if its table header has an
"n" column or the bold caption above it holds "n = ...". Default required words: excluded, unweighted.
"""
import argparse, re, sys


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


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--require", action="append")
    a = ap.parse_args()
    bad, missing = check(open(a.report, encoding="utf-8").read(), a.require or ("excluded", "unweighted"))
    if bad or missing:
        print("REPORT CHECK FAILED", bad[:10], "missing:", missing)
        sys.exit(1)
    print("report ok")
