#!/usr/bin/env python3
"""Self-test of every script on made-up data: each check must pass once and fail once on purpose.

    python3 selftest.py                 # prints "selftest ok"
    python3 selftest.py --keep FOLDER   # also leaves the made-up survey and its figures there, to look at
"""
import csv, json, os, sys, tempfile
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(__file__))
import prep, counts, check_report, charts, check_coding

HEAD = ["StartDate", "Status", "Progress", "Duration (in seconds)", "Finished", "ResponseId", "Agree", "Q1", "Q2", "Q3_1", "Q7"]
YES, NO = "I am 18 or older and agree.", "I do not agree."
ROWS = [  # status, progress, duration, finished, consent, Q1, Q2 (multi), Q3_1 (rating), Q7 (free)
    ("Survey Preview", "100", "10", "True", YES, "Vietnam", "A", "5 - High", ""),
    ("IP Address", "100", "300", "True", YES, "Vietnam", "A, Big, with comma", "5 - High", "write me at x@y.com"),
    ("IP Address", "100", "280", "True", YES, "Germany", "Big, with comma", "4 - Some", "fine"),
    ("IP Address", "100", "31", "True", NO, "", "", "", ""),
    ("IP Address", "20", "40", "False", YES, "Vietnam", "A", "", ""),
    ("IP Address", "100", "900", "True", YES, "Vietnam", "A", "2 - Low", "ok"),
]


def write(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(HEAD)
        w.writerow(["Start Date"] + ["question text"] * (len(HEAD) - 1))
        w.writerow(['{"ImportId":"startDate"}'] + ['{"ImportId":"x"}'] * (len(HEAD) - 1))
        for i, (st, pr, du, fi, ag, q1, q2, q3, q7) in enumerate(ROWS):
            w.writerow(["2026-12-01", st, pr, du, fi, "R_%d" % i, ag, q1, q2, q3, q7])


# ---- a second made-up survey, about bike sharing, for the figures, the coding and the findings format
WHY = ["Price", "No bike nearby", "Traffic, or unsafe roads", "Weather"]
PAY, FREE = ["Yes", "Only on rainy days", "No"], ["Same", "Less", "Nothing"]
NOTES = {1: "The bikes near my flat are always gone by eight.", 4: "xe hay bị hỏng", 9: "I like the new lanes.", 20: "Too expensive for a short ride."}


def bike_rows():
    """60 people; the numbers only need to be varied and fixed."""
    out = []
    for i in range(1, 61):
        town = "Riverton" if i % 5 < 2 else "Hilltop"
        pay = PAY[0 if i % 2 else 1 if i % 3 else 2]
        out.append({"ResponseId": "S%03d" % i, "Q1": town, "Q2": ("Bus", "Car", "Walk", "Bike", "Bus", "Walk", "Bus")[i % 7],
                    "Q3": ",".join(w for j, w in enumerate(WHY) if i % (j + 2) == 0),
                    "Q4_1": "%d - x" % (1 + i % 5), "Q4_2": "%d - x" % (3 + i % 3) if i % 9 else "Did not try", "Q4_3": "%d - x" % (1 + i % 4),
                    "Q5": pay, "Q6": "" if pay == "No" else FREE[i % 7 % 3], "Q7": NOTES.get(i, "")})
    return out


HILL, RIVER = {"label": "Hilltop", "where": {"Q1": ["Hilltop"]}}, {"label": "Riverton", "not": {"Q1": ["Hilltop"]}}
RATED = {"Q4_1": "Finding a bike", "Q4_2": "Unlocking it", "Q4_3": "Parking it"}
CHARTS = [
    {"file": "bars.svg", "form": "bars", "title": "Reasons not to ride", "column": "Q3", "highlight": ["Price"], "labels": {"Traffic, or unsafe roads": "Unsafe roads"}},
    {"file": "people.svg", "form": "people", "title": "Usual way to travel", "column": "Q2", "highlight": ["Bike"]},
    {"file": "lollipop.svg", "form": "lollipop", "title": "What goes well", "columns": list(RATED), "labels": RATED, "highlight": ["Q4_2"]},
    {"file": "grids.svg", "form": "grids", "title": "Usual way to travel", "column": "Q2"},
    {"file": "split.svg", "form": "split", "title": "Usual way to travel", "column": "Q2", "order": ["Bus", "Car", "Walk", "Bike"],
     "highlight": ["Bus"], "bracket": {"label": "Under own power", "answers": ["Walk", "Bike"]}},
    {"file": "breakout.svg", "form": "breakout", "title": "Usual way to travel", "column": "Q2", "highlight": ["Walk"],
     "open": {"label": "Something else", "heading": "What else", "answers": ["Walk", "Bike", "Car"]}},
    {"file": "diverging.svg", "form": "diverging", "title": "How each step felt", "columns": list(RATED), "labels": RATED, "ends": ["Very bad", "Very good"]},
    {"file": "glance.svg", "form": "glance", "title": "The survey at a glance", "cells": [
        {"column": "Q3", "answers": ["Price"], "label": "name price as a reason not to ride"}, {"column": "Q4_2", "label": "find unlocking easy"},
        {"column": "Q5", "answers": ["Yes"], "label": "would pay for a ride"}]},
    {"file": "flow.svg", "form": "flow", "title": "Would people pay, and what if walking is free?", "first": "Q5", "second": "Q6",
     "headings": ["Would you pay?", "And with a free option?"], "first_order": PAY, "second_order": FREE,
     "highlight": [["Only on rainy days", "Same"]], "aside": "not asked"},
    {"file": "stacked.svg", "form": "stacked", "title": "Would pay, by town", "column": "Q5", "order": PAY, "groups": [HILL, RIVER]},
    {"file": "dots.svg", "form": "dots", "title": "Share who would pay, by town", "column": "Q5", "answers": ["Yes"], "pair": [HILL, RIVER],
     "rows": [{"label": "Everyone"}, {"label": "Not by bus", "not": {"Q2": ["Bus"]}}]},
]
CODING = """### Q7. Anything else (n = 4 answered)

| Code | Meaning | Count | % of n |
|---|---|---|---|
| SUPPLY | Too few or broken bikes | 2 | 50% |
| COST | Price | 1 | 25% |
| OTHER | Fits no other code | 1 | 25% |

- SUPPLY: > "The bikes near my flat are always gone by eight." (S001)
- SUPPLY: > "xe hay bị hỏng" (S004) (Translation by the AI tool: the bikes often break down)

| ID | Codes |
|---|---|
| S001 | SUPPLY |
| S004 | SUPPLY |
| S009 | OTHER |
| S020 | COST |
"""
FINDING = """---
status: "draft"
---
## 1 Half would pay for a ride
Half (50%, 30 of 60) would pay.

![Bars of reasons not to ride, price 30](assets/bars.svg)

**Figure 1. Price is named most.** Q3, n = 47.

> "Too expensive for a short ride." (S020)

**What it means for the design:** show the price first (`inferred`).

**Keep in mind:** stated intent.

## 2 Conclusion
"""


def fails(call, word):
    """The call must refuse, and the message must name the reason."""
    try:
        got = call()
    except charts.ChartError as e:
        got = [str(e)]
    assert any(word in str(g) for g in got), "expected a problem about %r, got %s" % (word, got)


def test_report_scripts(d):
    src, folder = os.path.join(d, "bikes.csv"), os.path.join(d, "assets")
    data = bike_rows()
    with open(src, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, data[0])
        w.writeheader()
        w.writerows(data)
    cfg = {"source": src, "multi": {"Q3": WHY}, "free": ["Q7"], "ratings": ["Q4_"], "coded": ["Q7"], "charts_dir": folder, "charts": CHARTS}
    cfgp = os.path.join(d, "survey.json")
    json.dump(cfg, open(cfgp, "w", encoding="utf-8"))
    rows = counts.load(cfg)
    counts.check(rows, cfg)

    # charts: every form draws valid XML, and its printed counts are those counted here by hand
    assert {c["form"] for c in CHARTS} == set(charts.FORMS), "a form has no test figure"
    charts.main(["charts.py", cfgp])
    charts.main(["charts.py", cfgp, "--check"])
    drawn = charts.draw(rows, cfg)
    for name, svg in drawn.items():
        ET.fromstring(svg)
    price, asked = sum("Price" in r["Q3"] for r in data), sum(r["Q3"] != "" for r in data)
    assert "Price %d of %d" % (price, asked) in drawn["bars.svg"]
    hill = [r["Q5"] for r in data if r["Q1"] == "Hilltop"]
    assert "Hilltop %d of %d" % (hill.count("Yes"), len(hill)) in drawn["dots.svg"]
    assert drawn["people.svg"].count("<g transform") == len(data)
    path = os.path.join(folder, "bars.svg")
    open(path, "a", encoding="utf-8").write(" ")
    assert charts.stale(drawn, folder) == ["bars.svg"]
    os.remove(path)
    assert charts.stale(drawn, folder) == ["bars.svg"]
    charts.main(["charts.py", cfgp])
    one = lambda form, **new: lambda: charts.draw(rows, dict(cfg, charts=[dict(next(c for c in CHARTS if c["form"] == form), **new)]))
    fails(one("bars", highlight=["Prize"]), "Prize")
    fails(one("bars", labels={"Price": "x" * 80}), "too long")
    fails(one("people", order=["Bus"]), "leaves out")
    fails(one("split", bracket={"label": "x", "answers": ["Bus", "Bike"]}), "side by side")
    fails(one("split", column="Q3"), "select-all")
    fails(one("stacked", groups=[{"label": "Tiny", "where": {"Q7": [NOTES[1]]}}]), "under 10")
    fails(lambda: charts.draw(rows, dict(cfg, charts=[dict(CHARTS[0], form="pie")])), "no form")

    # open-answer coding
    ok = lambda t: check_coding.check(t, rows, ["Q7"])
    assert ok(CODING) == [], ok(CODING)
    fails(lambda: ok(CODING.replace("n = 4", "n = 5")), "n is 5")
    fails(lambda: ok(CODING.replace("| 2 | 50%", "| 3 | 75%")), "SUPPLY says 3")
    fails(lambda: ok(CODING.replace("always gone", "often gone")), "not verbatim under S001")
    fails(lambda: ok(CODING.replace('eight." (S001)', 'eight." (S009)')), "not verbatim under S009")
    fails(lambda: ok(CODING.replace("| S009 | OTHER |\n", "")), "S009")
    fails(lambda: ok(CODING.replace("| S020 | COST |", "| S020 | MONEY |")), "MONEY")
    fails(lambda: check_coding.check(CODING, rows, ["Q8"]), "Q8")
    assert len(check_coding.sample(rows, ["Q7"], 3)) == 3 == len(set(check_coding.sample(rows, ["Q7"], 3)))

    # findings format
    used = dict(cfg, charts=CHARTS[:1])
    find = lambda t: check_report.check_findings(t, rows, used, d)
    assert find(FINDING) == [], find(FINDING)
    for cut, word in (("30 of 60", "count such as"), ("![Bars", "figure with alt"), ("**Figure 1.", "caption"), ("(S020)", "quote with ID"),
                      ("`inferred`", "design lead"), ("**Keep in mind:**", "caveat"), ("## 2 Conclusion", "Conclusion")):
        fails(lambda: find(FINDING.replace(cut, "")), word)
    fails(lambda: find(FINDING.replace("Too expensive", "Very expensive")), "not verbatim under S020")
    fails(lambda: find(FINDING.replace("(S020)", "(S001)")), "not verbatim under S001")
    fails(lambda: find(FINDING.replace("assets/bars", "assets/none")), "figure file missing")
    fails(lambda: check_report.check_findings(FINDING, rows, cfg, d), "figure not used")


def main():
    d = tempfile.mkdtemp()
    raw, out, cfgp = (os.path.join(d, n) for n in ("raw.csv", "out.csv", "cfg.json"))
    write(raw)
    got = prep.main([raw, "--consent-col", "Agree", "--consent-yes", "I am 18", "--out", out])
    assert {k: len(v) for k, v in got.items()} == {"preview": 1, "unfinished": 1, "declined": 1, "kept": 3}, got
    kept = list(csv.DictReader(open(out)))
    assert [r["ResponseId"] for r in kept] == ["S001", "S002", "S003"]
    cfg = {"source": out, "multi": {"Q2": ["A", "Big, with comma"]}, "free": ["Q7"], "ratings": ["Q3_"],
           "expect": {"rows": 3, "counts": {"Q1": {"Vietnam": 2, "Germany": 1}, "Q2": {"A": 2, "Big, with comma": 2}}}}
    json.dump(cfg, open(cfgp, "w"))
    rows = counts.load(cfg)
    print(counts.check(rows, cfg))
    assert "n = 3, median 4, rated 4 or 5: 2 (67%)" in counts.md(rows, cfg)
    assert "Vietnam" in counts.cut(rows, "Q1", "Q1=Vietnam")
    bad = dict(cfg, expect={"counts": {"Q1": {"Vietnam": 3}}})  # the check must be able to fail
    try:
        counts.check(rows, bad)
        raise SystemExit("counts.check accepted a wrong expectation")
    except AssertionError:
        pass
    try:
        counts.check(rows, dict(cfg, multi={"Q2": ["A"]}))  # option list missing an option
        raise SystemExit("counts.check missed unmatched option text")
    except AssertionError:
        pass
    good = "---\nstatus: \"draft\"\n---\nTable (n = 3)\n42% said yes (n = 3); 3 rows excluded, unweighted.\n"
    assert check_report.check(good) == ([], [])
    bad_r, miss = check_report.check("---\nstatus: \"verified\"\n---\nHalf (50%) agree.\n")
    assert len(bad_r) == 2 and miss == ["excluded", "unweighted"], (bad_r, miss)
    keep = sys.argv[sys.argv.index("--keep") + 1] if "--keep" in sys.argv else tempfile.mkdtemp()
    os.makedirs(keep, exist_ok=True)
    test_report_scripts(keep)
    print("selftest ok")


if __name__ == "__main__":
    main()
