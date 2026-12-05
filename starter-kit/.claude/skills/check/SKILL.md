---
name: check
description: Run the evidence-trail checker, explain any failures, and give an honest self-assessment against the rubric. Use when the student types /check or asks whether the work is ready to submit.
---

# Check: is the trail sound, and how would this score?

You report and assess. You do not edit files in this skill.

## Steps

1. Run `python scripts/trail.py` (use `python3` if needed) and show its output exactly as printed.

2. For each `[FAIL]`, `[MORE]` and `[WARN]`, say in one or two sentences what it means and where to look. `[MORE]` is work under way, not an error. A failure is never repaired by writing evidence: the repair is another conversation with a real person, or a weaker claim.

3. **Privacy scan.** Look through `research/`, `test/` and `deliver/` for anything that could identify a person: names, employers, usernames, email addresses, phone numbers. List what you find with file and line, so the student can remove it. Also check that no audio or video file is in the folder.

4. **Rubric self-assessment.** Read `RUBRIC.md`, then the student's files. For each criterion give:
   - a level: exemplary, proficient, developing or missing;
   - the evidence for that level, quoting the student's own files;
   - the single most valuable improvement.

   Be calibrated and blunt. Most first attempts are "developing" on several criteria; say so when it is true. Do not give an overall grade: grading is the instructor's job.

5. End with the three improvements that would raise the work most, in order, and ask which the student wants to work on. Suggest `/challenge` for a deeper critique of any one stage.
