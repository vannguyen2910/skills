# Figure guide

`scripts/charts.py` draws every figure from the `charts` list in `survey.json`, so a figure cannot drift from the data. The keys of each form are in the header of the script; `scripts/selftest.py` holds a made-up example of every form, and `python3 scripts/selftest.py --keep FOLDER` draws them to look at.

## Which form fits which question

| Question in the survey | Form | Use it when | Avoid it when |
|---|---|---|---|
| Select-all, or one answer from many | `bars` (default) | People must compare sizes exactly | |
| One answer, small sample | `people` (one figure per person) | It helps to feel that these are people; up to 60 in a row | Bigger counts |
| Several items rated 1 to 5, share who rated 4 or 5 | `lollipop` | Many long rows of similar size, where full bars look heavy | Shares close to zero |
| The same 1 to 5 scale at several stages | `diverging` | Low and high answers both matter | Only the top share matters |
| One answer, 3 to 6 options that make a whole | `split`, with a `bracket` | Similar options together say something new | Select-all; a part under about 8% |
| One answer, 2 to 5 options about equally common | `grids` (10 x 10) | The point is "no clear winner" | Precise comparison |
| One answer where one group needs its reasons | `breakout` | "It ended" opens into why | More than one group to open |
| Two linked questions, same people | `flow` | The point is who changed their answer | More than about 4 answers on a side |
| One question across 2 or more groups, all answers | `stacked` | 2 to 4 answers | Select-all: use `dots` |
| One answer across two groups, in several cuts | `dots` | The gap between the groups is the point | A group under 10: the script refuses |
| The whole survey in a few numbers | `glance` | Opening figure, up to 4 shares | Shares that need comparing |

**Bars stay the default.** (General chart practice; no source was read for this guide.) People judge length along one baseline more exactly than area, dots in a grid or band width. Pick another form only when the question has a shape that bars hide (parts of a whole, a change, two poles), not for variety. A table is better when there are many small numbers.

**Idea, not in the script:** trust signs or features can be drawn where they would sit on an example profile or screen, each with its share beside it. It ties the numbers to the design, but it has to be drawn for one project, and the caption must say that the layout is an illustration.

## Rules
- One accent colour for the point of the figure, grey for the rest. Decide the point first; if nothing deserves the accent, highlight nothing. `diverging` uses two poles because its two sides mean opposite things.
- Counts are always printed, with percent beside them, so colour is never the only cue and a small n stays visible.
- The title inside the figure is neutral ("Reasons not to ride"). The takeaway is the bold caption in the report.
- Alt text in the report names the chart type, n and every count. The SVG carries its own label too.
- Text is 14 px or larger at the drawn width of 760 px. Do not shrink the figure below about 600 px on a page.
- Short labels go in `labels`; the exact answer stays in the data and in the appendix. Do not change its meaning.
- The script stops when a label is too long. It estimates text width, so still **open every figure and look**: overlaps, cut text, a highlight on the wrong row.
- After any change to the data or to `survey.json`, run `charts.py survey.json --check`, then draw again and compare the numbers in the text.
