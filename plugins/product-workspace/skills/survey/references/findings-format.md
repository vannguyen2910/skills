# Findings format

How to write the findings of a survey report (step 5). The structure is modelled on how Nielsen Norman Group presents a survey: Rosala & Banawa (2026), *AI in UX*, https://www.nngroup.com/articles/ai-in-ux-survey-26/. Only a summary of its structure was read, not the full article: open it before you cite or quote it (`verify`).

## Before writing: the insight check
Copy `templates/insight-check.md` and give each claim a row. Only `solid` and `good with a limit` become findings; an `overstated` claim is reworded first. A made-up example:

| Insight as first written | Figure and n | Counter-evidence | Rating | Wording to use |
|---|---|---|---|---|
| Riders want lower prices most | Price 30 of 44 (68%), Q3 | "No bike nearby" 20 of 44 | good with a limit | Among those who named a reason, price is named most |
| People prefer the bus over riding | Bus 25 of 60 (42%), Q2 | Walking and cycling together 26 of 60 (43%) | overstated | The bus is the most used single way, but as many people walk or cycle |
| Hilltop riders will pay | 18 of 36 say yes, Q5 | Riverton 12 of 24, the same share; stated intent | overstated | Half say they would pay, and the two towns do not differ |

## One finding = one numbered section

| Part | How it looks | Rule |
|---|---|---|
| Heading | `## 1 Price is the most named reason not to ride` | A full sentence that states the finding, no stronger than the number |
| Key number | `68% (30 of 44) name price.` | First sentence; the count and n beside every percentage |
| Figure | `![Bar chart of ..., n = 44: price 30, ...](assets/chart-reasons.svg)` | Neutral title inside the figure; alt text gives the counts |
| Caption | `**Figure 1. Price is named most.** Q3, n = 44.` | The takeaway in bold, then question and n |
| Quote | `> "exact words" (S020)` | Verbatim, one open answer, with its ID. It illustrates the finding and does not prove it |
| Translation | `> *Translation by the AI tool:* ...` | When the quote is not in the report's language. Keep the original above it, and check the translation against that same answer |
| Design lead | **What it means for the design:** ... (`inferred`). | A lead to test, not a decision |
| Caveat | **Keep in mind:** ... | The one limit that could change how this finding is read |

Aim for five to eight findings. If no open answer fits a finding, say so to the owner; do not stretch a quote. A quote from someone who gave a different answer to the closed question misleads, so check that person's row. Results that are striking but weak go in a short "Handle with care" list, not in a heading.

## After the findings, in this order
1. **Conclusion** with a table from insight to design lead to evidence.
2. **Answers to the research questions:** what the survey supports and what it cannot say. The owner marks a question answered.
3. **Hypothesis checks:** supports, partly supports, speaks against, or cannot say; with the figures, the counter-evidence and what would change the rating.
4. **Survey methodology**, **Limitations**, references and appendices. They come last so that readers meet the results first, but every AAPOR and CHERRIES row (`report-method.md`) stays covered. A short "About the numbers" paragraph at the top gives n, dates, the sample type and a pointer to the methodology.

## The check
`check_report.py report.md --findings survey.json` treats the numbered `## ` sections before `## N Conclusion` as findings. It fails when a part above is missing, when a quote is not verbatim under its ID, when a figure file is missing, or when a figure in `survey.json` is not used. It cannot judge whether the heading is too strong, whether the quote fits, or whether a translation is right: read those yourself.
