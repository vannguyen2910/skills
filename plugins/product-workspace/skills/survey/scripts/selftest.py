#!/usr/bin/env python3
"""Self-test of prep.py, counts.py and check_report.py on a tiny fake Qualtrics export. Run: python3 selftest.py"""
import csv, json, os, sys, tempfile

sys.path.insert(0, os.path.dirname(__file__))
import prep, counts, check_report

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
    print("selftest ok")


if __name__ == "__main__":
    main()
