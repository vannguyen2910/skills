# Survey report: method, checklist and lessons

Read this for step 5 (the report). Built on the master-thesis mentee survey (2026-12). The report restates counts; it never marks a research question answered.

## Sources and how far they were read

Re-open a source before you quote it. Item names below are paraphrased, not copied.

| Code | Source | What was read |
|---|---|---|
| AAPOR | AAPOR Disclosure Standards (aapor.org/standards-and-ethics/disclosure-standards): items A1 to A12 disclosed with the results, B1 to B7 on request | HTML page in full. The PDF was unreadable. Page dates conflict ("revised June 2026" and "Code as revised 4/2021"), so mark the year `verify` |
| CHERRIES | Eysenbach, G. (2004). Improving the quality of web surveys: the Checklist for Reporting Results of Internet E-Surveys (CHERRIES). *J Med Internet Res, 6*(3), e34. doi:10.2196/jmir.6.3.e34. 30 items in 8 categories | Full text; the table came as text. The 2012 correction (JMIR 14(1):e8) was not opened |
| NN/g | Rosala & Banawa (2026). *AI in UX* survey article (nngroup.com/articles/ai-in-ux-survey-26). Model for the findings format | Only a summary of its structure. Open it before you cite it (`verify`) |
| MOE | AAPOR Ad Hoc Committee on Credibility Interval (2012). Statement on credibility intervals and margins of sampling error. Page prints 10/07/2012 | HTML page in full. Key point: valid margins of sampling error cannot be built from nonprobability opt-in surveys |

**No source on open-ended coding or questionnaire wording was read.** State your coding method plainly and mark it `unknown`; do not cite an expert for it. A source you only saw as a snippet or abstract is `verify`.

## Process

1. **Read the sources** (a haiku fetch agent is enough) and write one note per source: what was read, what was not.
2. **Make the checklist** from the table below; set each row to `ready`, `partial` or `owner`.
3. **Check the insights** (`templates/insight-check.md`), then draw the figures (`figure-guide.md`).
4. **Write the report** from the counts file, findings first (`findings-format.md`, template `templates/survey-report.md`).
5. **Audit:** `check_report.py report.md --findings survey.json`, `charts.py survey.json --check`, `check_coding.py` if open answers were coded, and `counts.py ... --check`. Tick every checklist row; the report must say `unknown` where it cannot answer.
6. **Link** the report from the project's research-questions coverage table and research log, then rebuild the report hub. The owner recomputes three figures and decides exclusions.

## Checklist (21 rows)

| # | Item | Source |
|---|---|---|
| 1 | Who conducted the research, any sponsor | AAPOR A2 |
| 2 | Exact questionnaire wording, tool, version (appendix) | AAPOR A3; CHERRIES development |
| 3 | Population, sample frame, statement that it is a convenience sample | AAPOR A4, A5; CHERRIES design |
| 4 | How people were recruited, open or closed, where advertised (announcement as appendix) | AAPOR A5; CHERRIES recruitment |
| 5 | Mode, language, context | AAPOR A6; CHERRIES web, context |
| 6 | Dates of data collection | AAPOR A7; CHERRIES time and date |
| 7 | Number of completed responses; precision statement for a non-probability sample, no margin of error | AAPOR A8; MOE |
| 8 | Weighting, or an explicit "none used" | AAPOR A9; CHERRIES statistical correction |
| 9 | Processing and data-quality checks: exclusions with counts, incomplete rows, atypical timestamps | AAPOR A10; CHERRIES |
| 10 | General statement of limitations | AAPOR A11 |
| 11 | AI use disclosed: task and human oversight | AAPOR A12 |
| 12 | Ethics approval, informed consent, data protection | CHERRIES |
| 13 | Pre-testing and usability testing | CHERRIES development and testing |
| 14 | Mandatory or voluntary, incentives, items and screens, conditional questions, randomisation | CHERRIES administration |
| 15 | Completion rate and its definition; view and participation rates, or why they cannot be given | CHERRIES; AAPOR B5 |
| 16 | How duplicate entries were prevented or checked | CHERRIES |
| 17 | Subgroup results show their own n | AAPOR B6 |
| 18 | Questionnaire and announcement in an appendix | AAPOR A3; CHERRIES advertising |
| 19 | Every figure carries its n; percentages sit beside their n | House rule |
| 20 | Limits written down, including what multiple-choice questions under-report | House rule |
| 21 | The owner recomputes three figures from the export | House rule |

Where sources differ: CHERRIES defines three response-rate measures (view, participation, completion); AAPOR B5 speaks of participation rates for non-probability samples. Use the CHERRIES names because they are defined. Completion rate = finished ÷ agreed to consent; view and participation rates need unique visitors, which a Qualtrics export does not hold (`unknown`). I found no minimum number of responses in the items read (not a claim that none exists).

## Rules for the report

- Academic register for a thesis: numbered tables and figures with captions, author-year citations, a reference list, questionnaire as Appendix A, full tables as Appendix B, the announcement as Appendix C. Ask the owner for the school's formatting rules first; until given, use APA 7 author-year and say it is a temporary choice.
- Make it scannable: findings first, each in the parts of `findings-format.md`; then conclusion, research questions, hypothesis checks, methodology and limitations. Method is a two-column table plus an export-to-usable table. Keep the full tables in Appendix B.
- No significance tests and no margins of error for an opt-in sample. Between-group differences are "leads", with each group's n.
- Stated intent (willingness to pay, trust signs) is not behaviour. Say so beside the number.
- AI-draft notes sit in a removable box at the top. Status stays `draft` until the owner sets it; never `verified`.
- Unconfirmed items (ethics, pilot, duplicate prevention, channel per respondent, unique visitors) are written `unknown`, not guessed.

## Lessons from the first run

- **Qualtrics marks a consent decline as Finished.** Check the consent column, not only `Finished`. One "blank completed" response was in fact a decline; calling it blank was my error.
- Test a risky-text check on real data first: a phone-number pattern matched every date column. Skip metadata columns.
- A `%` inside a Python `%`-formatted string crashes it. Build report text with f-strings or `.replace`.
- A check you never saw fail is weak. `selftest.py` makes each check fail once on purpose.
- Compare the live survey with the questionnaire file before filling Appendix A; the options had drifted (Q4). Export from the survey tool.
- Currency answers to an open price question are not comparable: report medians per currency with their n, as rough.
- Open answers in another language than the questionnaire appear. Keep them verbatim.
- Do not read the raw export beyond counts; analyse only the anonymised file.
- **Three claims in the first draft were stronger than their numbers:** two rankings that rested on a gap under 10 points, and a leader that two similar options together equalled. The insight check comes before writing for this.
- **One translation was attached to the wrong answer.** The verbatim check passed, because it reads only the original. Read each translation beside the answer with the same ID.
- Copied figures go stale when the data or the exclusions change. Draw them from `survey.json` and run `--check`.
