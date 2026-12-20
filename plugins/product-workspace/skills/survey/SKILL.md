---
name: survey
description: "Prepare a Qualtrics export (consent-aware anonymise), count it with n beside every figure, and write a thesis-grade survey report against AAPOR and CHERRIES. Use for survey results, survey report, 'tổng hợp khảo sát', 'phân tích survey', 'viết báo cáo khảo sát'."
---

# Workflow: Survey results

Summarise a survey so every figure has its `n` and the limits are written down. The AI counts from the anonymised export, you recompute some of it yourself.

*Status: draft. Steps 0, 2 and 5 were used on the master-thesis mentee survey (2026-12, 87 usable responses); adjust them on your next project.*

Scripts are in this skill's `scripts/` (Python 3, no installs). Run `python3 -I scripts/selftest.py` once to see them work. Copy them to `work/survey/` or call them by full path.

| | |
|---|---|
| Working file | `work/survey-results.md` (copy `templates/survey-results.md` into `work/`) |
| Sources | The anonymised export (a CSV or table) and the question list in `work/sources/anonymised/` |
| Original data | `work/sources/_raw-private/` (raw export with names or emails: the AI does not read it) |
| Examples | `examples/`: the Travel Buddy sample, to see the shape. Do not copy its content |
| Final output | `work/survey-results.md`, status `verified` (owner sets it); optional report `work/survey/report.md` (step 5) |
| Folder rule | 3 or more survey files go in one `work/survey/` folder with an `index.md` card |

## Step 0: Prepare the export

**Who:** YOU run it · **Output:** the anonymised CSV in `work/sources/anonymised/`

```
python3 scripts/prep.py RAW.csv --consent-col <consent column> --consent-yes "<start of the yes answer>" --out ANON.csv
```

Without `--out` it only audits. It sorts rows into preview, unfinished, finished-but-declined-consent and kept, and flags fast, slow and blank rows. Qualtrics marks a consent decline as Finished, so the consent column matters. Only kept rows are written, with IDs S001.... It prints counts and IDs, never raw rows. Then read every free-text column yourself and remove names. The AI does not read the raw export.

**Check:** Do the counts of dropped rows add up to the export? **Failure sign:** A kept row whose consent answer is "no".

## Step 1: Method and sample

**Who:** YOU · **Output:** `## Method and sample`

Write the tool, the dates, how many responses are valid (and how many were dropped, and why), and how people were recruited. Say how the sample is skewed.

**Check:** Can someone tell who answered and who did not? **Failure sign:** A total with no count of dropped responses.

## Step 2: Count the results

**Who:** AI · **Input:** the anonymised export and the question list · **Output:** `## Key results (AI draft)`

> Use only the export and the question list. For each question give the result and `n`, the number who answered that question (not the total). Show the counts, and give a percentage only next to its `n`. Group free-text answers into themes with a short example each (verbatim, with the response ID). Write `unknown` where a question has no answers. Return only this section.

Count with a script, not by eye. Write `survey.json` (format in the header of `scripts/counts.py`):

```
python3 scripts/counts.py survey.json --suggest   # columns that look multi-select: list their options in "multi"
python3 scripts/counts.py survey.json             # tables with n
python3 scripts/counts.py survey.json --cut Q26 --by Q1=Vietnam   # group vs the rest, each with its n
python3 scripts/counts.py survey.json --check     # fails on wrong row count, sums, unmatched options, or an "expect" you set
```

Put the numbers you recomputed yourself in `expect`. Currency or other open numbers: report per unit with n, as rough.

**Failure sign:** A percentage with no `n`; counts that do not add up to the rows.

## Step 3: Check the numbers

**Who:** YOU · **Output:** `## Key results` (your checked version)

Recompute three results from the export yourself (a filter or a pivot table is enough) and compare them with the draft. If one is wrong, check them all.

**Check:** Do the counts match the export?

## Step 4: Surprises and limits

**Who:** AI, then YOU · **Output:** `## What surprised us`, `## Limits`

> From the checked results only, write what is surprising, each point naming the row it comes from. Then write the limits: the sample size, the skew, and what a multiple-choice question may under-report. Return only these two sections.

Edit the draft, then write what these results cannot support. Set `status` to `verified`.

## Step 5: Survey report (optional, for a thesis or paper)

**Who:** AI drafts, YOU decide · **Output:** `work/survey/report.md` (template `templates/survey-report.md`)

> Write a survey report from the counts file only, following `references/report-method.md`: build the 21-row checklist from AAPOR and CHERRIES, put each item where the report covers it, write `unknown` for anything only the owner can supply, and add no source you did not open. No margins of error or tests. Return only the report.

Then run `python3 scripts/check_report.py work/survey/report.md` and `counts.py survey.json --check`; both must pass. The report names the research questions it serves and updates their evidence column; it never marks one answered. Status stays `draft`; you recompute three figures, confirm exclusions and set the final status.

**Failure sign:** A claim from memory instead of a source you opened; a decline of consent counted as a response.
