#!/usr/bin/env python3
"""Add up friction counts by task step and write the '## Friction by step' section.

  python3 rollup.py work/task-analysis/index.md --friction work/heuristic-evaluation/friction.json

Each '## Task analysis ...' section needs a step table with 'Step' and 'Screens' columns (screen ids such as J1-01).
Run it again after a step table or friction.json changes.
"""
import argparse, json, os, re, sys

# the counting itself belongs to the friction-count skill next to this one
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "friction-count", "scripts"))
from friction import SOURCES, count, inputs  # noqa: E402

TITLE = "## Friction by step"
SCREEN = re.compile(r"\b(J\d+)\s*[-·]\s*(\d{2})\b")


def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def tasks(md):
    """[(title, [(step, [screen ids])])] from every task analysis section."""
    out = []
    for title, body in re.findall(r"^## (Task analysis[^\n]*)\n(.*?)(?=^## |\Z)", md, flags=re.M | re.S):
        head, steps = None, []
        for line in body.split("\n"):
            if not line.startswith("|"):
                if steps: break
                continue
            c = cells(line)
            if head is None:
                if "Step" in c and "Screens" in c: head = c
            elif not set("".join(c)) <= set("-: "):
                row = dict(zip(head, c))
                ids = [f"{j}-{n}" for j, n in SCREEN.findall(row.get("Screens", ""))]
                left = SCREEN.sub("", row.get("Screens", ""))
                if re.search(r"\d", left):
                    raise ValueError(f'{title}, step {row["Step"]}: write every screen in full (J1-01, J1-02), found "{row["Screens"]}"')
                steps.append((row["Step"], list(dict.fromkeys(ids))))
        if head is None:
            raise ValueError(f'"{title}" has no step table with "Step" and "Screens" columns')
        out.append((re.sub(r"^Task analysis\s*\d*\s*:?\s*", "", title) or title, steps))
    if not out:
        raise ValueError('no "## Task analysis ..." section found')
    return out


def group(steps):
    """Merge steps that share a screen, so no action is counted twice or split by guesswork."""
    groups = []  # [step names], [screen ids]
    for step, ids in steps:
        hit = [g for g in groups if set(g[1]) & set(ids)]
        new = [[s for g in hit for s in g[0]] + [step], list(dict.fromkeys([i for g in hit for i in g[1]] + ids))]
        if hit:
            at = groups.index(hit[0])
            groups = [g for g in groups if g not in hit]
            groups.insert(at, new)
        else:
            groups.append(new)
    return groups


def short(ids):
    return ", ".join(i.replace("-", " · ") for i in ids)


def section(md, data):
    screens, owner = data["screens"], {}
    parsed = tasks(md)
    for title, steps in parsed:
        for _, ids in steps:
            for i in ids:
                if owner.setdefault(i, title) != title:
                    raise ValueError(f'{i} is linked in both "{owner[i]}" and "{title}": its actions would be counted twice')
    out = [TITLE, "", SOURCES[data["source"]] + " Counted per screen, then grouped by the steps that use it. Steps that share a screen are shown together, because the actions cannot be split between them.", ""]
    for title, steps in parsed:
        total = count([])
        out += [f"### {title}", "", "| Steps | Screens | Tap | Swipe | Input | Extra |", "|---|---|---|---|---|---|"]

        def row(label, ids):
            counted = [i for i in ids if i in screens and not screens[i].get("explore")]
            c = count([m for i in counted for m in screens[i]["marks"]])
            for k, v in c.items(): total[k] += v
            notes = [f"{short([i])} {'explored' if i in screens else 'not counted'}" for i in ids if i not in counted]
            shown = short(counted) + (f" ({'; '.join(notes)})" if notes else "")
            values = [c["tap"], c["swipe"], inputs(c), c["extra"]] if counted else ["–"] * 4
            out.append("| " + " | ".join(str(x) for x in [label, shown.strip() or "none", *values]) + " |")

        for names, ids in group(steps):
            row(", ".join(names), ids)
        journeys = {i.split("-")[0] for _, ids in steps for i in ids}
        loose = sorted(i for i, e in screens.items() if i.split("-")[0] in journeys and i not in owner and not e.get("explore"))
        if loose: row("Not linked to a step", loose)
        out += [f'| **Total** | | **{total["tap"]}** | **{total["swipe"]}** | **{inputs(total)}** | **{total["extra"]}** |', ""]
        explored = sorted(i for i, e in screens.items() if i.split("-")[0] in journeys and e.get("explore"))
        if explored:
            c = count([m for i in explored for m in screens[i]["marks"]])
            out += [f'Explored outside the task, not in the total: {short(explored)} (taps {c["tap"]}, swipes {c["swipe"]}, inputs {inputs(c)}).', ""]
    return "\n".join(out)


def put_section(md, new):
    """Replace the section, or add it before the user journey, or at the end."""
    found = re.search(rf"^{TITLE}[ \t]*$.*?(?=^## |\Z)", md, flags=re.M | re.S)
    if found: return md[:found.start()] + new + "\n" + md[found.end():]
    journey = re.search(r"^## User journey", md, flags=re.M)
    if journey: return md[:journey.start()] + new + "\n" + md[journey.start():]
    return md.rstrip("\n") + "\n\n" + new


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("md", help="task analysis markdown")
    ap.add_argument("--friction", required=True, help="friction.json")
    a = ap.parse_args()
    try:
        md = open(a.md, encoding="utf-8").read()
        new = put_section(md, section(md, json.load(open(a.friction, encoding="utf-8"))))
    except (OSError, ValueError, KeyError) as err:
        sys.exit(f"Stopped, nothing written: {err}")
    open(a.md, "w", encoding="utf-8").write(new)
    print(f"wrote {a.md}")


if __name__ == "__main__":
    main()
