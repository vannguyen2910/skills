#!/usr/bin/env python3
"""Count the closed questions of an anonymised survey CSV as markdown tables, with n beside every figure.

    python3 counts.py survey.json             # tables
    python3 counts.py survey.json --check     # self-check, exit 1 on failure
    python3 counts.py survey.json --suggest   # columns that look multi-select, to fill "multi"
    python3 counts.py survey.json --cut Q26 --by Q1=Vietnam   # one question, group vs the rest

survey.json:
  {"source": "anonymised.csv",
   "multi":   {"Q12": ["option A", "option B, with a comma"]},   # exact option text, one list per column
   "free":    ["Q7", "Q21"],                                      # free text, not counted
   "ratings": ["Q22_", "Q23_"],                                   # column prefixes, cells like "4 - Important"
   "expect":  {"rows": 87, "counts": {"Q1": {"Vietnam": 37}}}}    # numbers you recomputed yourself
Two more keys are read by the other scripts: "charts" (charts.py) and "coded" (check_coding.py).
"""
import csv, collections as C, json, statistics, sys

META = {"StartDate", "EndDate", "RecordedDate", "Status", "Progress", "Duration (in seconds)", "Finished",
        "ResponseId", "DistributionChannel", "UserLanguage"}


def load(cfg):
    return list(csv.DictReader(open(cfg["source"], encoding="utf-8")))


def split_multi(cell, options):
    """Split a comma-joined cell. Option names may contain commas, so match the longest first."""
    found, rest = [], cell
    for o in sorted(options, key=len, reverse=True):
        if o in rest:
            found.append(o)
            rest = rest.replace(o, "", 1)
    return found, rest.replace(",", "").strip()


def rating(v):
    return int(v.split(" ")[0]) if v[:1].isdigit() else None


def is_rating(col, cfg):
    return col.startswith(tuple(cfg.get("ratings", ())))


def tables(rows, cfg):
    """column -> (n answered, [(answer, count)]). For multi-select, counts per option."""
    out, multi, free = {}, cfg.get("multi", {}), set(cfg.get("free", ()))
    for col in rows[0]:
        if col in META or col in free or col.endswith("_TEXT"):
            continue
        vals = [r[col] for r in rows if r[col] != ""]
        if col in multi:
            c = C.Counter()
            for v in vals:
                found, left = split_multi(v, multi[col])
                c.update(found)
                if left:
                    c["(unmatched text) " + left] += 1
            out[col] = (len(vals), c.most_common())
        elif is_rating(col, cfg):
            out[col] = (len(vals), sorted(C.Counter(v.split(" ")[0] for v in vals).items()))
        else:
            out[col] = (len(vals), C.Counter(vals).most_common())
    return out


def md(rows, cfg):
    lines = []
    for col, (k, items) in tables(rows, cfg).items():
        extra = ""
        if is_rating(col, cfg):
            nums = [x for x in (rating(r[col]) for r in rows if r[col]) if x is not None]
            if nums:
                top = sum(x >= 4 for x in nums)
                extra = ", median %s, rated 4 or 5: %d (%.0f%%)" % (statistics.median(nums), top, 100 * top / len(nums))
        note = "; multi-select, shares add to more than 100%" if col in cfg.get("multi", {}) else ""
        lines.append("\n**%s** (n = %d%s%s)\n\n| Answer | Count | %% of n |\n|---|---|---|" % (col, k, extra, note))
        lines += ["| %s | %d | %.0f%% |" % (a, c, 100 * c / k) for a, c in items]
    return "\n".join(lines)


def suggest(rows, cfg):
    skip = set(cfg.get("free", ())) | set(cfg.get("multi", {})) | META
    for col in rows[0]:
        vals = [r[col] for r in rows if r[col]]
        # a multi-select cell is a join of options, so its distinct values are many; a single choice repeats
        if col not in skip and not col.endswith("_TEXT") and vals and sum("," in v for v in vals) / len(vals) > 0.1 \
                and len(set(vals)) / len(vals) > 0.25:
            top = C.Counter(vals).most_common(1)[0][0][:60]
            print("%s: %d of %d cells contain a comma, %d distinct values, e.g. %r  (multi-select or free text?)"
                  % (col, sum("," in v for v in vals), len(vals), len(set(vals)), top))


def cut(rows, q, by):
    col, val = by.split("=", 1)
    groups = (("%s = %s" % (col, val), [r for r in rows if r[col] == val]),
              ("other %s" % col, [r for r in rows if r[col] not in ("", val)]))
    out = ["\n**%s by %s**\n\n| Group | n | Answers |\n|---|---|---|" % (q, col)]
    for name, g in groups:
        c = C.Counter(r[q] for r in g if r[q])
        out.append("| %s | %d | %s |" % (name, sum(c.values()), "; ".join("%s %d" % kv for kv in c.most_common())))
    return "\n".join(out)


def check(rows, cfg):
    t, exp = tables(rows, cfg), cfg.get("expect", {})
    if "rows" in exp:
        assert len(rows) == exp["rows"], "rows %d, expected %d" % (len(rows), exp["rows"])
    for col, (k, items) in t.items():
        if col not in cfg.get("multi", {}):
            assert sum(c for _, c in items) == k, "%s: counts do not add up to n" % col
        else:
            assert not [a for a, _ in items if a.startswith("(unmatched")], "%s: unmatched option text %s" % (col, items)
    for col, want in exp.get("counts", {}).items():
        got = dict(t[col][1])
        for a, n in want.items():
            assert got.get(a) == n, "%s %r: got %s, expected %s" % (col, a, got.get(a), n)
    return "check ok: %d closed questions, n = %d" % (len(t), len(rows))


def main(argv):
    cfg = json.load(open(argv[1]))
    rows = load(cfg)
    if "--check" in argv:
        try:
            print(check(rows, cfg))
        except AssertionError as e:
            print("CHECK FAILED:", e)
            sys.exit(1)
    elif "--suggest" in argv:
        suggest(rows, cfg)
    elif "--cut" in argv:
        print(cut(rows, argv[argv.index("--cut") + 1], argv[argv.index("--by") + 1]))
    else:
        print(md(rows, cfg))


if __name__ == "__main__":
    main(sys.argv)
