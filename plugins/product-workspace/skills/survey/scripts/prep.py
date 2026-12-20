#!/usr/bin/env python3
"""Audit and anonymise a Qualtrics CSV export. The OWNER runs this, not the AI tool.

    python3 prep.py RAW.csv --consent-col Agree --consent-yes "I am 18"            # audit only
    python3 prep.py RAW.csv --consent-col Agree --consent-yes "I am 18" --out OUT.csv

Rows are sorted into: preview, unfinished, finished but declined consent, kept. Qualtrics marks a person who
declines consent as Finished, so Finished alone is not enough. Only kept rows are written, with IDs S001...
Dropped from the output: the two header rows under the column names (question text, import ids), flow-id
columns, IP, location and recipient columns. Free text is NOT cleaned: cells that look like an email, link,
phone number or @handle are listed so you can edit by hand. Prints counts and IDs only, never raw rows.
"""
import argparse, csv, re, statistics, sys

META = {"StartDate", "EndDate", "RecordedDate", "Status", "Progress", "Duration (in seconds)", "Finished",
        "ResponseId", "DistributionChannel", "UserLanguage"}
DROP = {"Last Seen Flow Element ID", "Last Seen Question IDs", "IPAddress", "LocationLatitude",
        "LocationLongitude", "RecipientLastName", "RecipientFirstName", "RecipientEmail", "ExternalReference"}
RISK = re.compile(r"[\w.+-]+@[\w-]+\.\w+|https?://|www\.|(?<!\d)\+?\d[\d\s().-]{8,}\d|@\w{3,}")


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    head = rows[0]
    skip = 3 if len(rows) > 2 and "ImportId" in "".join(rows[2]) else 1  # Qualtrics adds 2 header rows
    return head, rows[skip:]


def sort_rows(head, data, consent_col, consent_yes):
    ix = {n: i for i, n in enumerate(head)}
    got = {"preview": [], "unfinished": [], "declined": [], "kept": []}
    for r in data:
        if r[ix["Status"]] == "Survey Preview":
            got["preview"].append(r)
        elif r[ix["Finished"]] != "True":
            got["unfinished"].append(r)
        elif consent_col and not r[ix[consent_col]].startswith(consent_yes):
            got["declined"].append(r)
        else:
            got["kept"].append(r)
    return ix, got


def flags(head, ix, kept):
    """Atypical rows to show the owner. Nothing is removed for these."""
    q = [i for i, n in enumerate(head) if n not in META and n not in DROP]
    dur = [(float(r[ix["Duration (in seconds)"]]), n) for n, r in enumerate(kept, 1)]
    med = statistics.median(d for d, _ in dur) if dur else 0
    out = ["median duration %d s" % med]
    out.append("fast (< 25%% of median): %s" % ["S%03d" % n for d, n in dur if d < 0.25 * med])
    out.append("slow (> 10x median): %s" % ["S%03d" % n for d, n in dur if d > 10 * med])
    out.append("blank (no question answered): %s" % ["S%03d" % n for n, r in enumerate(kept, 1)
                                                      if not any(r[i] for i in q)])
    return out


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("raw")
    p.add_argument("--consent-col", help="column holding the consent answer, e.g. Agree")
    p.add_argument("--consent-yes", default="", help="start of the answer that means yes")
    p.add_argument("--out", help="write kept rows here")
    a = p.parse_args(argv)
    head, data = read(a.raw)
    ix, got = sort_rows(head, data, a.consent_col, a.consent_yes)
    print("%d rows: %d preview, %d unfinished, %d finished but declined consent, %d kept"
          % (len(data), len(got["preview"]), len(got["unfinished"]), len(got["declined"]), len(got["kept"])))
    if got["unfinished"]:
        pr = [float(r[ix["Progress"]]) for r in got["unfinished"]]
        print("unfinished stopped at %d%% to %d%% progress" % (min(pr), max(pr)))
    if not a.consent_col:
        print("WARNING: no --consent-col, so a person who declined consent counts as kept")
    for line in flags(head, ix, got["kept"]):
        print(line)
    if a.out:
        keep = [i for i, n in enumerate(head) if n not in DROP]
        out = [[head[i] for i in keep]]
        for n, r in enumerate(got["kept"], 1):
            r = list(r)
            r[ix["ResponseId"]] = "S%03d" % n
            out.append([r[i] for i in keep])
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(out)
        for n, row in enumerate(out[1:], 1):
            for h, v in zip(out[0], row):
                if h not in META and RISK.search(v):
                    print("CHECK S%03d column %s: %s" % (n, h, v[:80]))
        print("wrote %d rows to %s. Read every free-text column yourself and remove names or companies." % (len(out) - 1, a.out))
    return got


if __name__ == "__main__":
    main()
