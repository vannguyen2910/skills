#!/usr/bin/env python3
"""Self-check: python3 test_rollup.py"""
import rollup as r


def table(*rows):
    return "| Step | What the user does | Screens |\n|---|---|---|\n" + "".join(f"| {s} | x | {ids} |\n" for s, ids in rows)


tap = {"a": "tap", "x": .1, "y": .1}
data = {"source": "screenshots", "screens": {
    "J1-01": {"marks": [tap]},
    "J1-02": {"marks": [tap, tap]},
    "J1-03": {"explore": True, "marks": [tap]},
    "J1-04": {"marks": [dict(tap, extra=True)]}}}
md = "# T\n\n## Task analysis 1: Find\n\n" + table((1, "J1-01"), (2, "J1 · 02"), (3, "J1-01, J1-03"), (4, ""), (5, "J1-09")) + "\n## User journey\n\nkeep\n"

assert r.group([("1", ["a"]), ("2", ["b"]), ("3", ["a", "b"])]) == [[["1", "2", "3"], ["a", "b"]]]
new = r.section(md, data)
assert "| 1, 3 | J1 · 01 (J1 · 03 explored) | 1 | 0 | 0 | 0 |" in new, new   # shared screen counted once
assert "| 4 | none | – | – | – | – |" in new and "J1 · 09 not counted" in new
assert "| Not linked to a step | J1 · 04 | 1 | 0 | 0 | 1 |" in new
assert "| **Total** | | **4** | **0** | **0** | **1** |" in new, new          # equals every non-explored screen
assert "Explored outside the task, not in the total: J1 · 03 (taps 1" in new

out = r.put_section(md, new)
assert out.index(r.TITLE) < out.index("## User journey") and "keep" in out
assert r.put_section(out, r.section(out, data)) == out, "running twice must not stack sections"

for bad in ("# nothing",
            "## Task analysis 1: A\n\n| Step | Effort |\n|---|---|\n| 1 | Low |\n",
            "## Task analysis 1: A\n\n" + table((1, "J1-01–02")),
            "## Task analysis 1: A\n\n" + table((1, "J1-01")) + "\n## Task analysis 2: B\n\n" + table((1, "J1-01"))):
    try:
        r.section(bad, data); raise AssertionError("should refuse: " + bad)
    except ValueError:
        pass
print("ok")
