#!/usr/bin/env python3
"""Self-check: python3 test_board.py"""
import copy, json, os, re, sys, tempfile
import board

data = {"title": "T </script>", "journeys": [{"title": "J", "code": "J1", "dir": "d", "screens": [["a", "A"], ["b", "B"]]}],
        "levels": {"fail": {"n": "Fails", "c": "#f00"}},
        "notes": [{"n": 1, "level": "fail", "at": "J1-01", "t": "x", "rows": [["Why", "y"]], "pins": [["J1-01", .5, .5]]}]}
assert board.check(data) == [], board.check(data)
assert board.check({}) and board.check(dict(data, notes=[])) == []

for change in ({"level": "nope"}, {"at": "J1-09"}, {"pins": []}, {"pins": [["J1-02", .5, .5]]}, {"pins": [["J1-01", 2, .5]]}, {"t": ""}, {"rows": [["one"]]}):
    bad = copy.deepcopy(data); bad["notes"][0].update(change)
    assert board.check(bad), f"should refuse {change}"
twice = copy.deepcopy(data); twice["notes"] *= 2
assert any("duplicate" in e for e in board.check(twice))

out = os.path.join(tempfile.mkdtemp(), "b.html")
board.render(data, out, no_embed=True)
page = open(out, encoding="utf-8").read()
assert "__DATA__" not in page and "__IMGS__" not in page and "__TITLE__" not in page
assert page.count("</script>") == 1, "data must not close the script tag"
assert "bottom = top + SH;" in page, "friction-count patches this line"

# the heuristic skill draws through this module
sys.path.insert(0, os.path.join(board.HERE, "..", "..", "heuristic-evaluation", "scripts"))
import build_whiteboard as h
example = json.load(open(os.path.join(board.HERE, "..", "..", "heuristic-evaluation", "examples", "grab-food-delivery.json"), encoding="utf-8"))
assert h.check(example) == [], h.check(example)
shaped = h.to_board(example)
assert shaped["tag"] == "UX-" and len(shaped["notes"]) == len(example["findings"]) and "Nielsen" in shaped["subtitle"]
broken = copy.deepcopy(example); broken["findings"][0]["sev"] = 9; del broken["findings"][1]["pins"]
assert len(h.check(broken)) == 2, h.check(broken)
print("ok")
