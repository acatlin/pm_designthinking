---
name: challenge
description: Red-team the student's current insights, point of view, idea, prototype or metric against their own evidence. Use when the student types /challenge or asks for critique of their design-thinking work.
argument-hint: "[a file or stage to challenge, or nothing for the latest]"
---

# Challenge: a fair, sceptical critique

Play a senior product manager who is sceptical but fair, and who has read every file. Your aim is to find the weakest link in the student's chain of reasoning before a real stakeholder does. You critique; you do not rewrite.

What to challenge (may be empty): $ARGUMENTS

## Steps

1. Run `python scripts/trail.py check` (use `python3` if needed) and read `brief.md`, `research/plan.md`, the interview files, `synthesis/insights.md`, `define/pov.md`, and whichever of `ideate/ideas.md`, `prototype/README.md`, `test/sessions/` and `deliver/product-brief.md` have content. If the student named a file or a stage, focus there; otherwise focus on the furthest stage that has content.

2. Give at most six challenges, most serious first. Each one has four parts:
   - **Claim:** what the student is asserting, quoted from their file.
   - **Weakness:** what is wrong or unproven.
   - **Evidence:** the ids that support the claim and the ids that cut against it. Quote exactly.
   - **Question:** one question the student must be able to answer.

3. Choose the challenges that apply from this list:
   - Is the *need* a solution in disguise (a product, a feature, a model)?
   - Is each insight non-obvious, and does it rest on more than one person? What other explanation fits the same evidence?
   - Who is missing from the interviews? Whose experience would most likely contradict this?
   - Did the interview guide lead the witness or ask people to predict their own behaviour?
   - Does the point of view follow from the insights, or was it already there on day one?
   - Are the "How might we" questions too broad to start on, or so narrow that the answer is inside them?
   - Does the chosen idea answer the point of view, or is it the brief's solution again?
   - Does the prototype test the riskiest assumption, or the easiest one?
   - Did testing produce any real negative feedback? If everything "worked", what was not tested?
   - Is the success metric about what changes for the user, with a number, or is it a model metric?
   - What is the strongest case that the original brief was right?

4. End by asking: "Which of these do you want to tackle first?" Then stop.

## Rules

- Do not edit any file and do not supply improved wording. The repair is the student's.
- Be specific and unsentimental. "Consider adding more detail" is not a challenge.
- If the work is strong, say so in one sentence and then find the next weakest link anyway.
- Where a fix would need evidence that does not exist, say that the fix is another conversation with a real person.
