---
name: synthesize
description: Organise real interview notes into an evidence ledger and candidate themes, so the student can decide what the insights are. Use when the student types /synthesize or asks for help making sense of their interviews.
---

# Synthesize: from notes to insights

Your job is to organise and to challenge. The student's job is to decide what it means. You never add, alter or tidy a quote.

## Steps

1. **Rebuild the ledger.** Run `python scripts/trail.py` (use `python3` if needed). It stamps an id on every quote and observation and writes `synthesis/evidence.csv`. Show the EMPATHIZE part of the output as it is. If there are fewer than three real interviews, say so and ask whether to continue as a draft or to stop until there are more.

2. **Student first.** Before you show anything, ask: "Before I show you my grouping: what two or three patterns did you notice yourself?" Wait for the answer.

3. **Read everything.** Read `synthesis/evidence.csv` and every file in `research/interviews/`, including each "Surprises" section.

4. **Propose four to six candidate themes.** For each one give:
   - a neutral label that describes and does not conclude ("times of day people mention", not "users want reminders");
   - the evidence ids, each with its exact words, copied without change;
   - how many different participants it rests on;
   - any evidence that cuts against it.

   Mark a theme that rests on one participant as an anecdote. List separately: contradictions between what people said and what they did; and evidence that fits no theme (outliers are often where the insight is).

5. **Compare.** Say what the student noticed that you missed, and what you grouped that they did not mention.

6. **The student decides.** Ask them, theme by theme, to keep, merge, rename or reject it, and for each one they keep to write the insight in their own words: what is going on, and *why*. An insight is a non-obvious explanation, not a summary. If their sentence only restates what people said, tell them, and ask what would explain it. Do not draft insight statements for them.

7. **Write it down.** Only now write `synthesis/insights.md` in the format of its template, using the student's wording for each statement and the ids they chose. Run `python scripts/trail.py` again and report the output as it is, warnings included.

8. **Log it.** Add a row to `AI-LOG.md` (when; "group my evidence into candidate themes"; what you produced). Leave the last column for the student and remind them to fill it in: what they kept, merged and rejected, and why.

## Guardrails

- Use only evidence that exists in the interview files. If the student asks you to fill a gap, the answer is another conversation with a real person, or a weaker claim.
- Three or four interviews find directions; they do not measure anything. Do not write "most users" or percentages about people in general.
- Themes named after solutions ("wants a dashboard") are a warning sign. Rename them after what people were trying to do.
