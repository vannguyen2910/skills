---
name: research-report
description: "Write the research report, an interview synthesis in six parts: key insights, objectives and method, insight list with strength, detailed findings with challenge, recommendations, limitations. Use for 'tổng hợp phỏng vấn', 'interview synthesis', 'báo cáo insight'."
---

# Workflow: Research report (interview synthesis)

Turn checked interview summaries (and, if you have them, survey figures) into one report that someone can read in a minute and check in an hour. Every insight says why it happens and what it means for the design, and carries its strength and its challenge, so nobody mistakes a few people's words for a finding about all users.

*Status: draft. Try it on a real project and adjust it to how you work before you rely on it.*

| | |
|---|---|
| Working file | `work/user-voice-synthesis.md` (the Evidence page in Stages is built from it). Start from `templates/research-report.md` |
| Sources | The checked summaries from `../interview/SKILL.md` (step 6) or the verified coding from `../user-voice-synthesis/SKILL.md` (step 6) |
| Final output | The working file, and every insight in it as a file in `insights/`: merged into an insight the hub already has, or new (`../add-insights/SKILL.md`). The working file links to each one |
| Example | `../../project/travel-app/work/user-voice-synthesis.md`: the Travel Buddy sample, to see the shape. Do not copy its content |

## The six parts

| Part | What it holds |
|---|---|
| 1. Summary of key insights | Three to five points in plain words, readable in one minute. Say "exploratory" here if there are fewer than five interviews |
| 2. Objectives and methodology | What the research is for and which decision it feeds; the research questions; a table of participants (code, situation, date); the methods and their status; who coded and how; how strength is rated |
| 3. Insight list | One row per insight in the insight hub: an ID column with its code as a plain link that opens it, then the insight, its strength, and what it rests on. The full statement lives in the insight file, not here |
| 4. Detailed findings | Per insight: the theme, a verbatim quote with the speaker's code, and a challenge. Say which research question each answers |
| 5. Recommendations | The most painful spot; the opportunities, each with the insights behind it and a priority with its reason; what to research next |
| 6. Limitations | What this data cannot conclude yet |

**An insight statement has three parts:** what people do or struggle with, why (from what they said, not from your guess), and what it means for the design. "Fragmentation" is a label, not an insight. If the reason is not in the sources, say the reason is not known yet and make finding it a research need.

**Strength is a house rule: say so in part 2.** *Strong*: at least five participants agree, and another kind of source agrees too. *Medium*: two kinds of source agree, but fewer than five participants. *Weak*: one source only, or the other source is not conclusive. With fewer than five interviews nothing can be Strong, and the report is exploratory. Themes become stable after roughly six to twelve interviews in a fairly uniform group (Guest, Bunce and Johnson, 2006), so one interview gives a lead, not a theme.

Three rules: the AI returns only its own part; every quote stays verbatim and carries the speaker's code (P1, P2: a code, never a name); a second person checks the coding when you can, and part 2 says whether that happened.

---

## Step 1: Draft the insight list

**Who:** AI
**Input:** The checked summaries (only these), the research questions in the goal
**Output:** Part 3 as a table, labelled "AI draft"

**Instruction:**
> Use only the checked summaries below. Write each insight as one statement with three parts: what people do or struggle with, why (taken from what they said), and what it means for the design. If the reason is not in the summaries, write that it is not known yet. Rate the strength with the rule below (strong, medium or weak), and say what it rests on: how many people, which kinds of source. An insight from one person is weak unless another source agrees. Do not invent a number or a quote. Say what you are unsure about. Return only the table.

**Check:** Open the summaries: does each insight, and each reason, rest on what they say?
**Failure sign:** "Users want..." built on one person; a reason the participant never gave; every insight is strong.

## Step 2: Check the strength · Gate A

**Who:** YOU
**Input:** Part 3 draft, the checked summaries
**Output:** Part 3 (final)

Re-rate each strength yourself against the rule. Cut an insight you cannot defend by pointing at a quote. Merge two that say the same thing. Count the participants behind each one.

**Gate A:** Can you point at a passage for every insight and every reason? Is any "strong" resting on fewer than five people?
**Failure sign:** The draft table copied unchanged; a survey of a handful of people used to call something strong.

## Step 3: Write the detailed findings

**Who:** AI
**Input:** Part 3 (final) and the checked summaries
**Output:** Part 4, one sub-heading per insight

**Instruction:**
> For each insight: a two-sentence description, the research question it answers, one verbatim quote with the speaker's code, and a challenge: the strongest argument that this insight is wrong or misleading, one other explanation, and data that disagrees or was left out. Never rewrite, shorten or invent a quote. Say the reason is not known where the summaries are silent. Return only this part.

**Failure sign:** A challenge that only repeats the insight in a softer voice; a quote with no speaker code.

## Step 4: Decide and write the rest · Gate B

**Who:** YOU
**Input:** Parts 3 and 4, the goal
**Output:** Parts 1, 2, 5 and 6 (part 3 is linked to the hub in step 5)

Write the summary last. In part 2 add the participants table and say who coded. In part 5 name the most painful spot and the opportunities (user needs, not features), and give each the insights behind it and a priority with its reason. Name what to research next. In part 6 say what the data cannot tell. Then put every insight into the hub (step 5).

**Gate B:** Could someone read part 1 alone and not be misled? Is every recommendation traced to an insight? Does part 2 say who coded and how strength is rated? Does part 6 say what the sample cannot show?
**Failure sign:** Recommendations that go straight to features; limitations that only say "small sample".

## Step 5: Put the insights into the hub · Gate C

**Who:** AI proposes, YOU decide
**Input:** Part 3, the insight files already in `insights/`
**Output:** Updated or new files in `insights/`, the `supports` property of the working file, and the code links in part 3

**Instruction:**
> For each insight in part 3, compare it with the insights already in the hub. If one says the same thing, propose merging: say which statement, source and strength lines change. If none does, propose a new insight. Return a table (the insight, merge into which code or new, what changes). Do not create or edit a file yet.

After you approve: merge by writing the three-part statement and the new source into the existing insight; create the rest with `../add-insights/SKILL.md`. Set `strength` on each. Then link every row of part 3 with its code (a markdown link to the insight file) and add the codes to `supports`.

**Gate C:** Does every insight in the report open an insight in the hub? Is the same insight never written twice? Is the full statement only in the insight file?
**Failure sign:** An insight that exists only in the report; two files for one insight; the statement copied into the report.

---

## The limit to state plainly

Interviews show what people **say** about what they did, a few people at a time. Treat every insight as a hypothesis, and test it later with behaviour.
