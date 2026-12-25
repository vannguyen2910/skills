#!/usr/bin/env python3
"""Check the coded open answers (templates/coding.md) against the anonymised CSV.

    python3 check_coding.py survey.json work/survey/coding.md
    python3 check_coding.py survey.json work/survey/coding.md --sample 15   # answers for the owner to recode

survey.json: "coded": ["Q7", "Q21"], the open questions that coding.md must cover.
For each question: n equals the answers in the CSV, every answer is coded, only codebook codes are used, every
count and percentage equals the rows with that code, and every quote is verbatim under its ID and has that code.
It cannot check whether a code or a translation is right: a person reads those against the answer itself.
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import counts


def check(text, rows, columns):
    bad = [] if columns else ['no "coded" list in the config']
    for q in columns:
        if q not in rows[0]:
            bad.append("%s is not a column of the data" % q)
            continue
        ans = {r["ResponseId"]: r[q].strip() for r in rows if r[q].strip()}
        m = re.search(r"^### %s\. .*?(?=^##|\Z)" % re.escape(q), text, re.M | re.S)
        if not m:
            bad.append("%s: section missing" % q)
            continue
        sec = m[0]
        n = re.search(r"n = (\d+) answered", sec)
        if not n or int(n[1]) != len(ans):
            bad.append("%s: n is %s, the data has %d" % (q, n[1] if n else "missing", len(ans)))
        pairs = re.findall(r"^\| (S\d+) \| ([^|]+) \|$", sec, re.M)
        coded = {i: [c.strip() for c in cs.split(",")] for i, cs in pairs}
        if set(coded) != set(ans) or len(pairs) != len(coded):
            bad.append("%s: coded IDs differ from the answers, or repeat: %s" % (q, sorted(set(coded) ^ set(ans))[:5]))
        book = {c: (int(k), int(p)) for c, k, p in re.findall(r"^\| ([A-Z]+) \| [^|]+ \| (\d+) \| (\d+)% \|$", sec, re.M)}
        loose = sorted({c for cs in coded.values() for c in cs} - set(book))
        if loose:
            bad.append("%s: codes not in the codebook: %s" % (q, loose))
        for code, (k, p) in book.items():
            real = sum(code in cs for cs in coded.values())
            if k != real or (ans and p != round(100 * real / len(ans))):
                bad.append("%s: %s says %d (%d%%), the table has %d" % (q, code, k, p, real))
        for ln in re.findall(r"^- .*> .*$", sec, re.M):
            m = re.match(r'- ([A-Z]+): > "(.*)" \((S\d+)\)', ln)
            if not m:
                bad.append('%s: quote not written as - CODE: > "text" (S001): %s' % (q, ln[:50]))
            elif not m[2].strip() or " ".join(m[2].split()) not in " ".join(ans.get(m[3], "").split()):
                bad.append("%s: quote is not verbatim under %s" % (q, m[3]))
            elif m[1] not in coded.get(m[3], []):
                bad.append("%s: quote %s is not coded %s" % (q, m[3], m[1]))
    return bad


def sample(rows, columns, k):
    """The same k answers every time, so that owner and AI recode the same ones."""
    every = [(q, r["ResponseId"]) for q in columns for r in rows if r[q].strip()]
    return sorted(random.Random(0).sample(every, min(k, len(every))))


if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1], encoding="utf-8"))
    rows, cols = counts.load(cfg), cfg.get("coded", [])
    if "--sample" in sys.argv:
        for q, i in sample(rows, cols, int(sys.argv[sys.argv.index("--sample") + 1])):
            print("| %s | %s | | |" % (q, i))
        sys.exit()
    bad = check(open(sys.argv[2], encoding="utf-8").read(), rows, cols)
    if bad:
        print("CODING CHECK FAILED\n  " + "\n  ".join(bad))
        sys.exit(1)
    print("coding ok: " + ", ".join(cols))
