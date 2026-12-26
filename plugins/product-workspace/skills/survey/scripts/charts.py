#!/usr/bin/env python3
"""Draw the figures of a survey report as SVG from the "charts" list in survey.json, counted with counts.py.

    python3 charts.py survey.json           # write every figure to "charts_dir"
    python3 charts.py survey.json --check   # exit 1 if a file is missing or no longer matches the data

survey.json (added to the keys that counts.py reads; which form fits which question: references/figure-guide.md):
  "charts_dir": "work/survey/assets",
  "charts": [{"file": "chart-problems.svg", "form": "bars", "title": "Neutral title", "column": "Q13",
              "labels": {"Exact answer text": "Shorter label"}, "highlight": ["Exact answer text"]}]

Keys every form takes: file, form, title, note (added to the line under the title), labels (exact answer or
column -> shown text). highlight always names the exact answer or column, not the short label.
  bars, people, lollipop   column (+ order), or columns ["Q22_1", ...] = share rated 4 or 5; highlight
  grids                    column (+ order); 2 to 5 answers
  split                    column (+ order), highlight, bracket {"label": "Together", "answers": [two or more, side by side]}
  breakout                 column (+ order of the answers kept whole), highlight,
                           open {"label": "Ended early", "heading": "Why", "answers": [...]}
  diverging                columns ["Q18_1", ...], ends ["Very negative", "Very positive"]; 1 to 5 ratings
  glance                   cells [{"column": "Q13", "answers": ["..."], "label": "are not sure about quality"}]; 1 to 4
  flow                     first, second (columns), headings [2 texts], highlight [[first answer, second answer]], aside
  stacked                  column, order, groups [{"label": "Vietnam", "where": {"Q1": ["Vietnam"]}},
                                                  {"label": "Elsewhere", "not": {"Q1": ["Vietnam"]}}]; 2 to 4 answers
  dots                     column, answers, pair [two groups as above], rows [{"label": "Everyone"}, {"label": .., "where": ..}]
A cell or dot on a rating column counts ratings 4 and 5 unless "answers" says otherwise, e.g. ["1", "2"].

One accent plus grey, and every figure prints its counts, so colour is never the only cue. The script stops,
and says what to change, when a label does not fit, an answer is not in the data, or a group is under 10 people.
"""
import collections as C, html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import counts

W, MIN_N = 760, 10
INK, MUTED, KEY, MID, SOFT, TINT = "#1c252e", "#4b5762", "#007867", "#5fa89b", "#b9dcd5", "#eaf5f2"
GREY, PALE, LINE, WARM, WARMSOFT = "#8a96a3", "#e3e8ec", "#c4cdd5", "#b5561c", "#ecc3a8"


class ChartError(Exception):
    pass


# ---- drawing helpers
def width(s, size, bold=False):
    """Rough Helvetica width, a little generous."""
    em = sum(0.3 if c in "iljtf.,:;'!|()I " else 0.9 if c in "mwMW%" else 0.7 if c.isupper() else 0.56 for c in str(s))
    return em * size * (1.06 if bold else 1)


def fit(s, room, size=15, bold=False):
    if width(s, size, bold) > room:
        raise ChartError("%r is too long for its place: give a shorter text (labels, title or note)" % str(s))
    return s


def wrap(s, room, size=14.5, bold=False, most=4):
    out = []
    for w in s.split():
        if out and width(out[-1] + " " + w, size, bold) <= room:
            out[-1] += " " + w
        else:
            out.append(fit(w, room, size, bold))
    if len(out) > most:
        raise ChartError("%r needs more than %d lines: give a shorter label" % (s, most))
    return out


def text(x, y, s, size=15, fill=INK, bold=False, anchor="start"):
    return '<text x="%.1f" y="%.1f" font-size="%g" fill="%s"%s text-anchor="%s">%s</text>' % (
        x, y, size, fill, ' font-weight="700"' if bold else "", anchor, html.escape(str(s)))


def rect(x, y, w, h, fill, r=0):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%g" fill="%s"/>' % (x, y, max(w, 0), h, r, fill)


def line(x1, y1, x2, y2, stroke=LINE, w=1):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%g"/>' % (x1, y1, x2, y2, stroke, w)


def dot(x, y, r, fill):
    return '<circle cx="%.1f" cy="%.1f" r="%g" fill="%s" stroke="#fff" stroke-width="2"/>' % (x, y, r, fill)


def person(x, y, fill, k=1.0):
    """A person 12 wide and 24 high at k = 1; x, y is the top left corner."""
    return '<g transform="translate(%.1f %.1f) scale(%.3f)" fill="%s"><circle cx="6" cy="4.5" r="4.5"/><path d="M0 24 v-7 a6 6 0 0 1 12 0 v7 z"/></g>' % (x, y, k, fill)


def pct(a, b):
    return "%.0f%%" % (100 * a / b)


def value(k, n):
    return "%d (%s)" % (k, pct(k, n))


def frame(spec, sub, height, alt, body):
    title, sub = spec["title"], (sub + " " + spec.get("note", "")).strip()
    fit(title, W - 24, 19, True), fit(sub, W - 24, 14.5)
    return "\n".join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="%s">' % (
        W, height, html.escape(title.rstrip("?.") + ("? " if title.endswith("?") else ". ") + alt)), rect(0, 0, W, height, "#fff"),
        text(12, 26, title, 19, INK, True), text(12, 50, sub, 14.5, MUTED), *body, "</svg>"]) + "\n"


def listed(items):
    return "; ".join("%s %d of %d" % (a, k, n) for a, k, n in items) + "."


def scale(x0, span, top, bottom):
    out = []
    for v in (0, 25, 50, 75, 100):
        x = x0 + span * v / 100
        out += [line(x, top, x, bottom, PALE), text(x, bottom + 20, "%d%%" % v, 14, MUTED, False, "middle")]
    return out


# ---- counting helpers
class Data:
    def __init__(self, rows, cfg):
        self.rows, self.cfg = rows, cfg

    def picked(self, row, col):
        """The answers in one cell: a list, so that single choice, multi-select and ratings read alike."""
        if col not in row:
            raise ChartError("column %r is not in the data" % col)
        v = row[col]
        if v == "":
            return []
        if col in self.cfg.get("multi", {}):
            found, left = counts.split_multi(v, self.cfg["multi"][col])
            if left:
                raise ChartError("%s has text that matches no option: run counts.py --check" % col)
            return found
        return [v.split(" ")[0]] if counts.is_rating(col, self.cfg) and v[:1].isdigit() else [v]

    def known(self, col, answers):
        seen = {a for r in self.rows for a in self.picked(r, col)} | set(self.cfg.get("multi", {}).get(col, ()))
        if counts.is_rating(col, self.cfg):
            seen |= set("12345")
        for a in answers:
            if a not in seen:
                raise ChartError("%s: no one gave the answer %r (check the exact text)" % (col, a))

    def share(self, col, answers=None, rows=None):
        """(people who gave one of the answers, people who answered). Default on a rating: 4 or 5."""
        if not answers:
            if not counts.is_rating(col, self.cfg):
                raise ChartError("%s: say which answers to count" % col)
            answers = ["4", "5"]
        self.known(col, answers)
        got = [self.picked(r, col) for r in (self.rows if rows is None else rows) if r[col] != ""]
        return sum(any(a in answers for a in g) for g in got), len(got)

    def group(self, spec, rows=None):
        """Rows that match "where" and not "not". A blank cell belongs to neither side."""
        rows = self.rows if rows is None else rows
        for key, want in (("where", True), ("not", False)):
            for col, answers in spec.get(key, {}).items():
                self.known(col, answers)
                rows = [r for r in rows if self.picked(r, col) and any(a in answers for a in self.picked(r, col)) == want]
        return rows

    def items(self, spec):
        """[(key, shown label, count, n)], largest first unless "order" says otherwise."""
        lab = spec.get("labels", {})
        if "columns" in spec:
            out = [(c, lab.get(c, c)) + self.share(c) for c in spec["columns"]]
            out.sort(key=lambda i: -i[2] / i[3])
            keys = set(spec["columns"])
        else:
            col = spec["column"]
            got = [self.picked(r, col) for r in self.rows if r.get(col, "") != ""] or self.picked(self.rows[0], col)
            c = C.Counter(a for g in got for a in g)
            keys = set(c) | set(self.cfg.get("multi", {}).get(col, ()))
            order = spec.get("order") or [a for a, _ in c.most_common()]
            left = [a for a in c if a not in order]
            if left:
                raise ChartError("%s: \"order\" leaves out %s" % (col, left))
            keys |= set(order)
            out = [(a, lab.get(a, a), c[a], len(got)) for a in order]
        marked = spec.get("highlight", [])
        for a in list(lab) + ([marked] if isinstance(marked, str) else marked):
            if a not in keys:
                raise ChartError("%r in labels or highlight is not an answer or column of this figure" % a)
        return out

    def sub(self, spec, items):
        ns = sorted({i[3] for i in items})
        of = "n = %d" % ns[0] if len(ns) == 1 else "n = %d to %d" % (ns[0], ns[-1])
        if "columns" in spec:
            return "%s to %s, rated 4 or 5 of 5, %s." % (spec["columns"][0], spec["columns"][-1], of)
        return "%s, %s, %s." % (spec["column"], "select all that apply" if spec["column"] in self.cfg.get("multi", {}) else "one answer", of)


def big_enough(name, n):
    if n < MIN_N:
        raise ChartError("group %r has %d people: a group under %d is not read" % (name, n, MIN_N))


def short(items):
    return listed([i[1:] for i in items])


# ---- one function per form
def bars(d, spec):
    items, key = d.items(spec), spec.get("highlight", ())
    o, y = [line(330, 66, 330, 66 + 36 * len(items))], 70
    for a, lab, k, n in items:
        on = a in key
        o += [text(320, y + 17, fit(lab, 308, 15, on), 15, INK if on else MUTED, on, "end"), rect(331, y + 2, 330 * k / n, 22, KEY if on else GREY, 3),
              text(331 + 330 * k / n + 8, y + 18, value(k, n), 15, INK if on else MUTED, on)]
        y += 36
    return frame(spec, d.sub(spec, items), y + 4, short(items), o)


def people(d, spec):
    items, key = d.items(spec), spec.get("highlight", ())
    most = max(i[2] for i in items)
    if most > 60:
        raise ChartError("%d figures in one row are too small to read: use bars" % most)
    step, o, y = min(11.6, 390 / most), [], 70
    for a, lab, k, n in items:
        on = a in key
        o.append(text(262, y + 18, fit(lab, 250, 15, on), 15, INK if on else MUTED, on, "end"))
        o += [person(274 + j * step, y + 2, KEY if on else GREY, step * 0.8 / 11.6) for j in range(k)]
        o.append(text(274 + k * step + 8, y + 18, value(k, n), 15, INK if on else MUTED, on))
        y += 36
    return frame(spec, d.sub(spec, items) + " One figure is one person.", y + 4, short(items), o)


def lollipop(d, spec):
    items, key = d.items(spec), spec.get("highlight", ())
    x0, span, y, bottom = 262, 400, 84, 78 + 36 * len(items)
    o = scale(x0, span, 68, bottom)
    for a, lab, k, n in items:
        on, x = a in key, x0 + span * k / n
        c = KEY if on else GREY
        o += [text(x0 - 12, y + 5, fit(lab, x0 - 24, 15, on), 15, INK if on else MUTED, on, "end"), line(x0, y, x, y, c, 3), dot(x, y, 9, c),
              text(x + 16, y + 5, value(k, n), 15, INK if on else MUTED, on)]
        y += 36
    return frame(spec, d.sub(spec, items), bottom + 34, short(items), o)


def grids(d, spec):
    items, o, deep = d.items(spec), [], 1
    if not 2 <= len(items) <= 5:
        raise ChartError("grids take 2 to 5 answers, not %d: use bars" % len(items))
    for i, (_, lab, k, n) in enumerate(items):
        x, full, words = 12 + i * 150, round(100 * k / n), wrap(lab, 140)
        deep = max(deep, len(words))
        o += [rect(x + (j % 10) * 13, 72 + (9 - j // 10) * 13, 11, 11, KEY if j < full else PALE, 2) for j in range(100)]
        o += [text(x, 232, pct(k, n), 23, INK, True), text(x + 62, 232, "(%d)" % k, 14.5, MUTED)]
        o += [text(x, 255 + 19 * j, l, 14.5) for j, l in enumerate(words)]
    return frame(spec, d.sub(spec, items) + " One square is 1 percent.", 252 + 19 * deep, short(items), o)


def split(d, spec):
    if spec["column"] in d.cfg.get("multi", {}):
        raise ChartError("%s is select-all, so its shares are not parts of one whole: use bars" % spec["column"])
    items, key, br = d.items(spec), spec.get("highlight", ()), spec.get("bracket")
    items = [i for i in items if i[2]]
    order, inside, x, o, pos, deep = [i[0] for i in items], br["answers"] if br else [], 12, [], {}, 1
    at = [order.index(a) if a in order else -9 for a in inside]
    if br and (len(at) < 2 or at != list(range(at[0], at[0] + len(at))) or at[0] < 0):
        raise ChartError("the bracket answers must be two or more parts that stand side by side: set \"order\"")
    for a, lab, k, n in items:
        w = 736 * k / n
        if w < 62:
            raise ChartError("%r is too small a part (%d of %d) for a split bar: use bars" % (lab, k, n))
        fill, ink = (KEY, "#fff") if a in key else (SOFT, INK) if a in inside else (PALE, INK)
        words = wrap(lab, w - 8, 14.5, a in key)
        deep = max(deep, len(words))
        o += [rect(x, 104, w - 2, 74, fill), text(x + 8, 137, pct(k, n), 21, ink, True), text(x + 8, 162, "%d of %d" % (k, n) if w > 80 else k, 14, ink)]
        o += [text(x + 4, 200 + 19 * j, l, 14.5, INK if a in key else MUTED, a in key) for j, l in enumerate(words)]
        pos[a] = (x, x + w - 2)
        x += w
    alt = short(items)
    if br:
        a, b, n = pos[inside[0]][0], pos[inside[-1]][1], items[0][3]
        both = sum(i[2] for i in items if i[0] in inside)
        s = "%s: %s" % (br["label"], value(both, n))
        long = width(s, 15, True) > b - 12  # no room to the left of the bracket's end, so start at its start
        o += ['<path d="M%.1f 98 v-8 H%.1f v8" fill="none" stroke="%s" stroke-width="1.5"/>' % (a, b, INK),
              text(a if long else b, 82, fit(s, W - a - 12 if long else b - 12, 15, True), 15, INK, True, "start" if long else "end")]
        alt += " %s together %d of %d." % (br["label"], both, n)
    return frame(spec, d.sub(spec, items) + " The whole bar is everyone who answered.", 197 + 19 * deep, alt, o)


def breakout(d, spec):
    op = spec["open"]
    col, marked = spec["column"], spec.get("highlight", ())
    if col in d.cfg.get("multi", {}):
        raise ChartError("%s is select-all, so its shares are not parts of one whole: use bars" % col)
    d.known(col, op["answers"])
    items = d.items({k: v for k, v in spec.items() if k != "order"})
    whole = [i for i in items if i[0] not in op["answers"]]
    if spec.get("order"):
        if set(spec["order"]) != {i[0] for i in whole}:
            raise ChartError("\"order\" must list the answers that stay whole: %s" % [i[0] for i in whole])
        whole.sort(key=lambda i: spec["order"].index(i[0]))
    rest = [i for i in items if i[0] in op["answers"]]
    n, m = items[0][3], sum(i[2] for i in rest)
    x, o, top = 12, [], [(i[1], i[2]) for i in whole] + [(op["label"], m)]
    for i, (lab, k) in enumerate(top):
        w, last = 736 * k / n, i == len(top) - 1
        o += [rect(x, 70, w - 2, 60, SOFT if last else PALE), text(x + 10, 96, fit(value(k, n), w - 14, 17, True), 17, INK, True),
              text(x + 10, 118, fit(lab, w - 14, 14.5), 14.5, INK if last else MUTED)]
        x += w
    a, h = 748 - 736 * m / n, 36 * len(rest) + 34
    o += ['<path d="M%.1f 130 H746 V168 H190 Z" fill="%s"/>' % (a, TINT), rect(190, 168, 556, h, TINT),
          text(206, 192, fit("%s (%d people)" % (op["heading"], m), 530, 15, True), 15, INK, True)]
    y = 206
    for a, lab, k, _ in rest:
        on = a in marked
        o += [text(446, y + 17, fit(lab, 240, 15, on), 15, INK if on else MUTED, on, "end"), rect(456, y + 1, 200 * k / rest[0][2], 22, KEY if on else GREY, 3),
              text(456 + 200 * k / rest[0][2] + 8, y + 17, value(k, m), 15, INK if on else MUTED, on)]
        y += 36
    return frame(spec, d.sub(spec, items), y + 8, listed([(l, k, n) for l, k in top]) + " Of the %d: " % m + listed([(i[1], i[2], m) for i in rest]), o)


def diverging(d, spec):
    """Centred on the neutral answer. shortcut: five-point ratings only, add other scales when a survey uses one."""
    lab, ends, data, unrated = spec.get("labels", {}), spec["ends"], [], False
    d.items(dict(spec, highlight=[]))  # checks the columns and labels
    for col in spec["columns"]:
        got = [d.picked(r, col)[0] for r in d.rows if r[col] != ""]
        c = [got.count(v) for v in "12345"]
        if set(got) & {"0", "6", "7", "8", "9", "10"}:
            raise ChartError("%s is not a 1 to 5 rating" % col)
        unrated |= sum(c) < len(got)
        data.append((lab.get(col, col), c, len(got)))
    left, right = max(c[0] + c[1] + c[2] / 2 for _, c, _ in data), max(c[2] / 2 + c[3] + c[4] for _, c, _ in data)
    k = (670 - 230) / (left + right)
    x0, y, o, lx = 230 + left * k, 104, [], 196
    for nm, c in zip(("1 " + ends[0], "2", "3", "4", "5 " + ends[1]), (WARM, WARMSOFT, PALE, MID, KEY)):
        o += [rect(lx, 66, 14, 14, c, 2), text(lx + 20, 78, nm, 14, MUTED)]
        lx += 36 + width(nm, 14)
    fit("x", W - lx + 20, 14)
    for nm, c, n in data:
        o.append(text(184, y + 20, fit(nm, 172, 15, True), 15, INK, True, "end"))
        x = x0 - (c[0] + c[1] + c[2] / 2) * k
        for v, col in zip(c, (WARM, WARMSOFT, PALE, MID, KEY)):
            if v:
                o.append(rect(x, y, max(v * k - 2, 1), 28, col))
            x += v * k
        o += [text(x0 - (c[0] + c[1] + c[2] / 2) * k - 8, y + 20, c[0] + c[1], 15, MUTED, False, "end"), text(x + 6, y + 20, value(c[3] + c[4], n), 15, INK, True)]
        y += 44
    ns = sorted({n for _, _, n in data})
    sub = "Number of people, n = %s. Left: rated 1 or 2. Right: rated 4 or 5." % (ns[0] if len(ns) == 1 else "%d to %d" % (ns[0], ns[-1]))
    if unrated:
        o.append(text(196, y + 14, "Answers without a rating are not drawn, but they count in n.", 14, MUTED))
        y += 24
    return frame(spec, sub, y + 2, "Rated 4 or 5: " + listed([(l, c[3] + c[4], n) for l, c, n in data]) + " Rated 1 or 2: " + listed([(l, c[0] + c[1], n) for l, c, n in data]), o)


def glance(d, spec):
    o, alt, cells = [], [], spec["cells"]
    if not 1 <= len(cells) <= 4:
        raise ChartError("glance takes 1 to 4 cells, not %d" % len(cells))
    for i, cell in enumerate(cells):
        a, b = d.share(cell["column"], cell.get("answers"))
        x, y, full = 12 + (i % 2) * 374, 72 + (i // 2) * 164, 10.0 * a / b
        o += [rect(x, y, 362, 150, TINT, 10), text(x + 16, y + 58, pct(a, b), 44, INK, True)]
        for k in range(10):
            px, py = x + 142 + k * 20.6, y + 24
            o.append(person(px, py, "#c3ced4", 1.4))
            if full > k:  # the last person is filled in part
                cid = "%s-%d-%d" % (os.path.splitext(spec["file"])[0], i, k)
                o.append('<clipPath id="%s"><rect x="%.1f" y="%.1f" width="%.1f" height="40"/></clipPath><g clip-path="url(#%s)">%s</g>' % (
                    cid, px, py, 16.8 * min(1, full - k), cid, person(px, py, KEY, 1.4)))
        o += [text(x + 18, y + 90 + 20 * j, l, 16, INK, True) for j, l in enumerate(wrap(cell["label"], 330, 16, True, 2))]
        o.append(text(x + 18, y + 134, "%d of %d (%s)" % (a, b, cell["column"]), 14.5, MUTED))
        alt.append((cell["label"], a, b))
    return frame(spec, "Each row of ten people stands for 100 percent of those who answered.", 72 + 164 * ((len(cells) + 1) // 2), listed(alt), o)


def flow(d, spec):
    f, s, hot = spec["first"], spec["second"], [tuple(p) for p in spec.get("highlight", [])]
    for col in (f, s):
        if col in d.cfg.get("multi", {}):
            raise ChartError("%s is select-all: a flow needs one answer per person" % col)
    lab = spec.get("labels", {})
    links = C.Counter((r[f], r[s]) for r in d.rows if r[f] and r[s])
    n1, n2 = C.Counter(r[f] for r in d.rows if r[f]), C.Counter(b for (_, b), c in links.items() for _ in range(c))
    ends = []
    for col, n, key in ((f, n1, "first_order"), (s, n2, "second_order")):
        order = spec.get(key) or [a for a, _ in n.most_common()]
        if sorted(order) != sorted(n):
            raise ChartError("%s: \"%s\" must list these answers: %s" % (col, key, sorted(n)))
        ends.append([(a, n[a]) for a in order])
    for p in hot:
        if p not in links:
            raise ChartError("highlight: no one answered %r and then %r" % p)
    for a in lab:
        if a not in n1 and a not in n2:
            raise ChartError("labels: %r is not an answer of %s or %s" % (a, f, s))
    k, lx, rx, o, front = 266 / sum(n1.values()), 226, 520, [], []
    tops, low = [], 0
    for side, room in zip(ends, (196, 210)):
        y, t = 100, {}
        for a, n in side:
            t[a] = y
            y += max(n * k, 19 * len(wrap(lab.get(a, a), room, 15, True)) + 19) + 22
        tops.append(t)
        low = max(low, y)
    ly, ry = tops
    for x, a, h in ((lx + 12, "end", spec["headings"][0]), (rx, "start", spec["headings"][1])):
        o.append(text(x, 82, fit(h, x - 12 if a == "end" else W - x - 12, 14.5), 14.5, MUTED, False, a))
    out, into, thin = dict(ly), dict(ry), 0
    for l, n in ends[0]:
        for r, _ in ends[1]:
            c = links.get((l, r), 0)
            if not c:
                continue
            a, b, h, m, on = out[l], into[r], c * k, (lx + 12 + rx) / 2, (l, r) in hot
            o.append('<path d="M%g %.1f C%.1f %.1f %.1f %.1f %g %.1f V%.1f C%.1f %.1f %.1f %.1f %g %.1f Z" fill="%s" stroke="#fff" stroke-width="1"/>' % (
                lx + 12, a, m, a, m, b, rx, b, b + h, m, b + h, m, a + h, lx + 12, a + h, SOFT if on else "#e9edf0"))
            thin = thin + 1 if h < 15 else 0  # numbers on thin bands step to the right, so they do not overlap
            front.append(text(lx + 22 + 26 * (thin % 4), a + h / 2 + 5, c, 14.5, INK if on else MUTED, on))
            out[l] += h
            into[r] += h
        gone = n - sum(links.get((l, r), 0) for r, _ in ends[1])
        if gone:
            thin = thin + 1 if gone * k < 15 else 0
            front.append(text(lx + 22 + 26 * (thin % 4), out[l] + gone * k / 2 + 5, "%d: %s" % (gone, spec.get("aside", "no second answer")), 14.5, MUTED))
    o += front
    for l, n in ends[0]:
        on, words = any(p[0] == l for p in hot), wrap(lab.get(l, l), 196, 15, True)
        o.append(rect(lx, ly[l], 12, n * k, KEY if on else GREY, 2))
        o += [text(lx - 12, ly[l] + 14 + 19 * j, w, 15, INK, on, "end") for j, w in enumerate(words)]
        o.append(text(lx - 12, ly[l] + 14 + 19 * len(words), value(n, sum(n1.values())), 15, MUTED, False, "end"))
    for r, n in ends[1]:
        words = wrap(lab.get(r, r), 210, 15, True)
        o.append(rect(rx, ry[r], 12, n * k, GREY, 2))
        o += [text(rx + 24, ry[r] + 14 + 19 * j, w, 15) for j, w in enumerate(words)]
        o.append(text(rx + 24, ry[r] + 14 + 19 * len(words), value(n, sum(n2.values())), 15, MUTED))
    return frame(spec, "%s, n = %d, then %s, n = %d." % (f, sum(n1.values()), s, sum(n2.values())), int(low),
                 listed([("%s, then %s" % (lab.get(l, l), lab.get(r, r)), links[(l, r)], n) for l, n in ends[0] for r, _ in ends[1] if (l, r) in links]), o)


def stacked(d, spec):
    col, lab = spec["column"], spec.get("labels", {})
    if col in d.cfg.get("multi", {}):
        raise ChartError("%s is select-all, so its shares are not parts of one whole: use dots" % col)
    order = [i[0] for i in d.items(spec)]
    cols = {2: ((KEY, "#fff"), (PALE, INK)), 3: ((KEY, "#fff"), (SOFT, INK), (PALE, INK)),
            4: ((KEY, "#fff"), (MID, INK), (SOFT, INK), (PALE, INK))}.get(len(order))
    if not cols:
        raise ChartError("stacked takes 2 to 4 answers, not %d: use a table" % len(order))
    o, lx, y, alt = [], 214, 108, []
    for a, (c, _) in zip(order, cols):
        o += [rect(lx, 66, 14, 14, c, 2), text(lx + 20, 78, lab.get(a, a), 14.5, MUTED)]
        lx += 40 + width(lab.get(a, a), 14.5)
    if lx - 20 > W:
        raise ChartError("the answers do not fit in one legend row: give shorter labels")
    for g in spec["groups"]:
        rows = d.group(g)
        got = C.Counter(d.picked(r, col)[0] for r in rows if r[col] != "")
        n, x, thin = sum(got.values()), 214, 0
        big_enough(g["label"], n)
        words = wrap(g["label"], 190, 15, True, 2)
        o += [text(202, y + 16 + 18 * j, w, 15, INK, True, "end") for j, w in enumerate(words)]
        o.append(text(202, y + 16 + 18 * len(words), "n = %d" % n, 14.5, MUTED, False, "end"))
        for a, (c, ink) in zip(order, cols):
            v, w = got[a], 534 * got[a] / n
            if not v:
                continue
            o.append(rect(x, y, max(w - 2, 1), 52, c))
            mid, bold = x + w / 2 - 1, c == KEY
            if w > 84:
                o.append(text(mid, y + 32, "%s (%d)" % (pct(v, n), v), 15, ink, bold, "middle"))
            elif w > 38:
                o += [text(mid, y + 23, pct(v, n), 14, ink, bold, "middle"), text(mid, y + 42, "(%d)" % v, 14, ink, bold, "middle")]
            else:
                thin += 1
                if thin > 1:
                    raise ChartError("group %r has several very small parts: use a table" % g["label"])
                o.append(text(min(max(mid, 244), 718), y - 5, "%s (%d)" % (pct(v, n), v), 14, INK, False, "middle"))
            x += w
        alt.append("%s: %s" % (g["label"], listed([(lab.get(a, a), got[a], n) for a in order])))
        y += 76
    return frame(spec, "%s, one answer. Percent (number) of each group." % col, y, " ".join(alt), o)


def dots(d, spec):
    x0, span, o, y, alt, pair = 290, 376, [], 128, [], spec["pair"]
    bottom = 104 + 54 * len(spec["rows"])
    second = x0 + 48 + width(pair[0]["label"], 15, True)
    o += [dot(x0 + 8, 73, 8, KEY), text(x0 + 24, 78, pair[0]["label"], 15, INK, True), dot(second, 73, 8, GREY),
          text(second + 16, 78, fit(pair[1]["label"], W - second - 20), 15, MUTED)] + scale(x0, span, 94, bottom)
    for row in spec["rows"]:
        rows, got = d.group(row), []
        for g in pair:
            got.append(d.share(spec["column"], spec.get("answers"), d.group(g, rows)))
            big_enough("%s, %s" % (row["label"], g["label"]), got[-1][1])
        (a, n), (b, m) = got
        xa, xb = x0 + span * a / n, x0 + span * b / m
        side = 1 if xa >= xb else -1  # each count stands on the outer side of its dot
        o += [text(x0 - 78, y + 5, fit(row["label"], x0 - 90, 15, True), 15, INK, True, "end"), line(xb, y, xa, y, LINE, 5), dot(xb, y, 9, GREY), dot(xa, y, 9, KEY),
              text(xa + 15 * side, y + 5, "%d of %d" % (a, n), 14.5, INK, True, "start" if side > 0 else "end"),
              text(xb - 15 * side, y + 5, "%d of %d" % (b, m), 14.5, MUTED, False, "end" if side > 0 else "start")]
        alt.append("%s: %s %d of %d, %s %d of %d." % (row["label"], pair[0]["label"], a, n, pair[1]["label"], b, m))
        y += 54
    what = ", ".join(spec.get("labels", {}).get(a, a) for a in spec["answers"]) if spec.get("answers") else "rated 4 or 5 of 5"
    return frame(spec, "%s: %s. Percent of each group; read the counts too." % (spec["column"], what), bottom + 34, " ".join(alt), o)


FORMS = {f.__name__: f for f in (bars, people, lollipop, grids, split, breakout, diverging, glance, flow, stacked, dots)}


def draw(rows, cfg):
    """file name -> SVG."""
    out, d = {}, Data(rows, cfg)
    for spec in cfg.get("charts", []):
        name = spec.get("file", "?")
        try:
            if spec["form"] not in FORMS:
                raise ChartError("no form %r; choose from %s" % (spec["form"], ", ".join(FORMS)))
            if name in out or os.path.basename(name) != name:
                raise ChartError("file must be a plain name, used once")
            out[name] = FORMS[spec["form"]](d, spec)
        except KeyError as e:
            raise ChartError("%s: %s is missing" % (name, e))
        except ChartError as e:
            raise ChartError("%s: %s" % (name, e))
    return out


def stale(drawn, folder):
    """Names whose file is missing or differs from what the data gives now."""
    def old(f):
        path = os.path.join(folder, f)
        return open(path, encoding="utf-8").read() if os.path.exists(path) else None
    return [f for f, svg in drawn.items() if old(f) != svg]


def main(argv):
    cfg = json.load(open(argv[1], encoding="utf-8"))
    folder = cfg.get("charts_dir", "work/survey/assets")
    try:
        drawn = draw(counts.load(cfg), cfg)
    except ChartError as e:
        sys.exit("CHART FAILED: %s" % e)
    if not drawn:
        sys.exit('CHART FAILED: no "charts" list in %s' % argv[1])
    if "--check" in argv:
        old = stale(drawn, folder)
        if old:
            sys.exit("CHARTS OUT OF DATE: " + ", ".join(old))
        print("charts ok: %d figures" % len(drawn))
        return
    os.makedirs(folder, exist_ok=True)
    for f, svg in drawn.items():
        open(os.path.join(folder, f), "w", encoding="utf-8").write(svg)
    print("wrote %d figures to %s. Look at each one before you use it." % (len(drawn), folder))


if __name__ == "__main__":
    main(sys.argv)
