# Notes

Working notes for whoever teaches from, or extends, this workspace. See `MISSION.md` for the why.

## Who the learners are

- Graduate data science students. Strong on statistics, modelling and code; no design or product background. Assume scepticism towards anything that sounds soft.
- They have Claude Code. The assignment is agentic by design (files, scripts, a built prototype), not chat-only.
- The lessons on the site are written to the student ("you"). The instructor-only material lives in `instructor/`, which is not published.

## Teaching decisions

- **Evidence first.** Every lesson opens with a sourced fact or a sourced statement from practice, not with a definition. Every claim links to its source; a claim that could not be verified against a fetched page was left out.
- **One glossary.** Terms follow `reference/glossary.html` everywhere: the five d.school *modes* (Empathize, Define, Ideate, Prototype, Test), *point of view*, *How might we*, *insight*, *need*.
- **Retrieval over re-reading.** Each lesson ends with a quiz that includes questions from earlier lessons (spacing and interleaving), and with a think-then-reveal exercise where the learner must produce something before seeing a model answer.
- **Fair quizzes.** Within a question every option has the same number of words, and lengths in characters stay close. `tests/content.test.ts` enforces this in CI, so the rule cannot erode.
- **AI never stands in for a user.** Simulated participants are for rehearsing the interviewer's technique only. The starter kit's checker refuses simulated material as evidence.
- **Three different problems.** The lecture demonstration (course recommender), the assignment (screen-time forecast) and the tutor's practice briefs are different on purpose, so that watching the demonstration does not give away the assignment.

## Conventions

- Lessons: `lessons/000N-dash-case.html`, numbered in teaching order, four to six in total (a test enforces the count).
- Shared look: `assets/css/course.css`. No inline `<style>` and no `style=""` attributes (the HTML validator rejects them).
- Interactive pieces are TypeScript in `src/`, bundled to one classic script so that pages also open from disk.
- British spelling in running text is fine; American spelling for the d.school mode names (Empathize).
- No real names of students or interviewees anywhere in the repository.

## The six lessons

| # | File | Title | The one win |
| --- | --- | --- | --- |
| 1 | `lessons/0001-why-design-thinking.html` | The right answer to the wrong question | Spot a solution-first brief and rewrite its first sentence as a question about a person |
| 2 | `lessons/0002-the-process.html` | Five modes, and why they loop | Name the five modes, say what each produces, and tell whether a team should be diverging or converging |
| 3 | `lessons/0003-empathize-and-define.html` | From interviews to a point of view | Write interview questions about the past, and turn notes into a point of view: user, need, insight |
| 4 | `lessons/0004-ideate-prototype-test.html` | Many ideas, one cheap test | Name the riskiest assumption behind an idea and design a prototype that tests it in under an hour |
| 5 | `lessons/0005-design-thinking-in-product-management.html` | Where it fits in product management | Run a four-risk check on any request for a model |
| 6 | `lessons/0006-jobs-to-be-done.html` | Jobs to Be Done | Rewrite a need as a job story and name what the product would be hired instead of |

Lesson 5 was written first and is the pattern: copy its page shell, its order of parts and its voice.

## How to write a lesson

**Anatomy, in this order.** Progress bar and eyebrow (`Lesson N of 6 · about M minutes`); `h1`; `.lede`; `.callout.win` with one win; two to four `h2` sections of knowledge, each opening with something sourced; one inline SVG figure if a picture carries the idea; a `.callout.ds` box that translates into data science terms and says where the analogy breaks; one `.reveal` exercise where the learner writes before seeing a worked answer; `.callout.source` naming one primary source with its reading time and a caveat; `.callout.ask` linking `../tutor.html`, the glossary and the cheat sheet; one `section.quiz`; a `.meta` line with the date sources were read; `.pager`. Target 900 to 1,300 words of prose. One idea per lesson: when in doubt, cut.

**Sources.** Use only what is in `instructor/research/*.md` and marked verified there, or what you fetch and read yourself. Nothing tagged `[UNVERIFIED]`. Quote exactly, inside `<q>` or `<blockquote>`, and link the quotation to the page that carries it. Say who paid for a study when someone did. Do not repeat the viral failure statistics (85%, 87%, 80%, 95%) as facts; `04-data-science.md` traces each one. Videos re-uploaded by third parties are not linked.

**Voice.** Written to the student as "you". Plain words, short sentences, no hype, no rhetorical flourishes. Define a term where it first appears and link it to the glossary. British spelling in running text; the mode names keep the d.school's spelling (Empathize) and a capital letter. Speak to a sceptical, quantitative reader: hypotheses, validation, proxies, samples. Then say where the analogy stops.

**Terms.** Use the glossary's words and no synonyms: *mode* (not stage or phase, except when describing another model), *point of view*, *How might we* question, *insight*, *need* (a verb), *riskiest assumption*, *discovery*, *outcome*, *output*. Glossary anchors: `design-thinking`, `human-centered-design`, `mode`, `empathize`, `define`, `ideate`, `prototype`, `test`, `three-lenses`, `diverge-converge`, `double-diamond`, `solution-first-brief`, `proxy-metric`, `say-do-gap`, `extreme-user`, `empathy-map`, `insight`, `need`, `point-of-view`, `how-might-we`, `assumption`, `riskiest-assumption`, `low-fidelity`, `wizard-of-oz`, `feedback-grid`, `iteration`, `synthetic-user`, `discovery`, `delivery`, `four-risks`, `outcome`, `output`, `guardrail`, `job-to-be-done`, `job-statement`, `evidence-trail`, `product-brief`. Link as `../reference/glossary.html#anchor`. A new term needs a new glossary entry.

**Examples.** Three problems are reserved and must not be worked through in a lesson: the course recommender (the lecture demonstration, including its Registrar's memo), the screen-time forecast (the assignment), and the churn model and reading summarizer (alternative briefs). Invent a different small example and say that it is invented. No real names of private people; no names of the instructor or the institution.

**Quizzes.** Five to seven questions as JSON inside `section.quiz` (see lesson 5). Quiz id `lesson-N`; question ids `lN-q1`, `lN-q2`. Four options, one right. Every option of a question has the same number of words and lengths within 12 characters of each other; no "all of the above"; no raw `<` in the JSON. From lesson 2 on, the last two questions reach back to earlier lessons and begin "From lesson N." Each `why` explains the right answer in one or two sentences. Test understanding and application, not trivia.

**Figures.** Inline SVG with `class="diagram"`, `role="img"` and an `aria-label` that says what the picture shows. Draw with the diagram classes in `course.css` (`box`, `box-plain`, `line`, `m-empathize` ... `m-test`, `t-title`, `t-small`), never with fixed colours or `style` attributes. Keep the `viewBox` about 480 wide so that labels stay readable on a phone. Marker ids must be unique on the page.

**Before calling it done.** `npm run build`, `npx html-validate lessons/<file>`, `node --test tests/content.test.ts`; then open the page in a browser at desktop and phone widths and read it through.

## Open questions for the instructor

- Pairs or individuals for the assignment? The kit works for both; pairs are recommended (one asks, one takes notes).
- Does the institution require anything for class projects that involve interviewing people? `starter-kit/research/consent.md` carries a plain-language consent script and privacy rules; add local requirements there.
- Jobs to Be Done is included as lesson 6 and a short section of the lecture. A full session on it (switch interviews, job maps, outcome statements) is a natural follow-on topic.
