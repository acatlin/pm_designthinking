# Design sprint in a repo

One week. One brief. Three real people. One tested prototype. An AI teammate that does the legwork and leaves the thinking to you.

Read `brief.md` first: it is the problem you have been handed. Then follow the steps below. `RUBRIC.md` says how the work is graded.

## What you need

- Claude Code, installed and signed in
- Python 3.9 or later (standard library only; nothing to install)
- Git
- Three people who are not in this course and are willing to talk to you for 20 minutes

## Set up (10 minutes)

1. Unzip this folder somewhere sensible and open a terminal in it.
2. `git init`, then commit the untouched kit: `git add -A && git commit -m "Start: untouched kit"`. You will commit after every step, so that the history shows how your thinking moved.
3. Start Claude Code in this folder: `claude`. Accept the workspace trust prompt, so that the project's settings and skills load.
4. Type `/tutor`. The tutor reads the brief, finds out what you already know, and gets you started.

Optional: `/output-style learning` makes Claude Code explain more and leave small pieces for you to do yourself.

## The three rules

1. **The AI never stands in for a person.** It may not invent, complete or polish a quote, an observation or a test reaction. Simulated interviews are for rehearsal, live in `practice/`, and are never evidence.
2. **You do the judging.** The AI organises, proposes, challenges and builds. You decide what the insight is, which need matters, which idea to pursue and what a test showed.
3. **Keep the trail.** Every claim points back to evidence. `python scripts/trail.py` checks that it does. In its report, `MORE` means under way, `TODO` means not reached yet, `WARN` is a judgement call, and `FAIL` means a link in the trail is broken.

## The week

Times are a guide: about six hours in all.

### Step 1. Frame and plan (45 minutes)

- **You:** read `brief.md`. Before anything else, write down what you would build today if you had to. Fill in `research/plan.md`: what you need to learn, your assumptions, who you will talk to, and six to eight open questions.
- **With Claude Code:** `/tutor` to pressure-test your questions. Then `/interview-practice` to rehearse with a simulated person and get coaching on how you ask.
- **Done when:** your guide has no "would you ..." questions and no mention of a solution. Commit.

### Step 2. Empathize (three conversations of 20 minutes, plus write-up)

- **You:** read `research/consent.md` and use its script. Interview at least three real people. Ask about the last time; follow the emotion; never pitch. The same day, write each conversation up as `research/interviews/P1.md` (copy `_TEMPLATE.md`): their words on lines starting with `>`, and what they *did* under Observations.
- **With Claude Code:** `python scripts/trail.py` stamps an id on every quote and builds `synthesis/evidence.csv`. Ask: *"Read P1.md. Which of my notes are their words and which are my interpretation? Don't change anything."*
- **Done when:** three files with `consent: yes` and `source: real`. Commit.

### Step 3. Define (60 minutes)

- **You:** note the patterns you see before you ask the AI. Fill in `synthesis/empathy-map.md`.
- **With Claude Code:** `/synthesize` groups your evidence into candidate themes; you keep, merge, rename or reject them, and you write each insight. Write your point of view and "How might we" questions in `define/pov.md`. Then `/challenge` and answer what it throws at you.
- **Done when:** every insight cites evidence from at least two people, and your point of view says how it differs from the brief. Commit.

### Step 4. Ideate (30 minutes)

- **You:** five minutes alone (or with your partner) writing ideas in `ideate/ideas.md`, before the AI sees the question.
- **With Claude Code:** *"Here are my ideas. Add ten that are different in kind from mine: try a constraint, an analogy from another field, and the opposite of my favourite. Mark them (AI)."* Converge with the table in the file. Name the riskiest assumption.
- **Done when:** fifteen or more ideas, one chosen, one riskiest assumption. Commit.

### Step 5. Prototype (60 minutes)

- **With Claude Code:** `/prototype` agrees what you are testing, proposes the cheapest form, and builds it in `prototype/`. For a data or AI idea it fakes the model's output by hand.
- **You:** try it yourself once. Resist polishing. Fill in "What would prove us wrong" in `prototype/README.md`, and `test/plan.md`.
- **Done when:** a person could do something with it in two minutes. Commit.

### Step 6. Test (two sessions of 15 minutes, plus write-up)

- **You:** put the prototype in front of at least two real people, one of them new. Give a task, then be quiet and watch. Write up `test/sessions/T1.md` and `T2.md` (copy `_TEMPLATE.md`).
- **With Claude Code:** *"Compare T1 and T2 with our riskiest assumption. What does the evidence support, contradict and leave unknown? Then propose the smallest change to the prototype, and make it when I approve."* Use `/prototype` with the change you want; it keeps the old version.
- **Done when:** at least one change made because of what a person did or said. Commit.

### Step 7. Deliver (60 minutes)

- **You:** write `deliver/product-brief.md`: one page to the person who sent the brief, with a success metric that measures what changes for the user. Write `deliver/reflection.md` yourself, without the AI. Complete the last column of `AI-LOG.md`.
- **With Claude Code:** `/check` runs the trail checker, scans for personal details, and assesses the work against the rubric. Fix what it finds by going back to the evidence.
- **Done when:** `python scripts/trail.py` reports nothing failed and nothing left to finish, and you can explain every warning. Commit, and submit as your instructor asks.

## Commands

| Command | What it does |
| --- | --- |
| `/tutor [question]` | A Socratic tutor for this brief. Also try `quiz me`, `recap`. |
| `/interview-practice` | Rehearse with a simulated person; get coached on your questions. Rehearsal only. |
| `/synthesize` | Stamp ids, build the evidence ledger, propose themes for you to judge. |
| `/challenge [stage]` | A sceptical product manager goes through your reasoning. |
| `/prototype [change]` | Build or revise the cheapest testable prototype. |
| `/check` | Trail check, privacy scan and rubric self-assessment. |
| `python scripts/trail.py` | The evidence-trail checker on its own (`python3` on some systems). |

## What you submit

Your repository (private, shared with your instructor) or a zip of this folder, containing: three or more interview files, insights, a point of view, fifteen or more ideas, a prototype with its README, two or more test sessions, a one-page product brief, a reflection and your AI log.

## If you get stuck

Type `/tutor` and say where you are stuck. If Claude Code offers to write your insights, your point of view or your reflection for you, say no: that is the part you are here to learn.
