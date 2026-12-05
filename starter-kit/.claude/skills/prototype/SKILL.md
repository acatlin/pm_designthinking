---
name: prototype
description: Build the cheapest prototype that lets a real person react to the student's chosen idea. Use when the student types /prototype or asks to build or change the prototype.
argument-hint: "[what to change, or nothing to build the first version]"
---

# Prototype: build a question, not a product

A prototype exists to test one assumption with a real person this week. Rough is a feature: people give honest feedback on something that looks unfinished, and the student will not be tempted to defend it.

Request (may be empty): $ARGUMENTS

## Steps

1. **Check the ground.** Read `define/pov.md` and `ideate/ideas.md`. If there is no chosen idea, or no riskiest assumption, stop and say what is missing. Do not choose for the student.

2. **Agree what is being tested.** Ask: "What is the one thing you need to learn by putting this in front of someone?" Check it against the riskiest assumption in `ideate/ideas.md` and settle the wording with the student.

3. **Offer forms, cheapest first.** Give two or three options with what each can and cannot teach:
   - a paper sketch or storyboard the student draws and photographs;
   - a clickable single page with made-up content;
   - a "Wizard of Oz" script in which the student plays the software by hand.

   Recommend the cheapest one that tests the assumption, and let the student choose. If they choose paper, write a shot list for the sketches and stop there.

4. **Build it (if a page).** Write `prototype/index.html`:
   - one self-contained file: no network requests, no build step, opens by double-click;
   - two to four screens at most, with obvious navigation;
   - deliberately rough styling, so that it reads as a sketch;
   - realistic made-up content, with a visible "made up for this prototype" label;
   - for a data or AI idea, hand-written model output for two or three realistic cases. Do not build, train or call a model;
   - nothing from the interviews that could identify a person.

   If a first version exists and the student asked for a change, make that change only, and keep the previous version as `prototype/v1.html` (then `v2.html`, and so on) so that the history shows what testing changed.

5. **Fill in `prototype/README.md`.** Write "Tests assumption", "What is faked" and "What a person can do with it". Ask the student for "What would prove us wrong" and record their answer in their words.

6. **Hand over.** Tell the student how to open the file, and give them the opening line for a test: "This is a rough idea, not a finished product. Show me what you'd do." Remind them not to explain or defend it, and not to polish it further before a real person has seen it.

7. Run `python scripts/trail.py` and report the output. Add a row to `AI-LOG.md`, leaving the last column for the student.
