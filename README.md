# Design Thinking for Data Scientists

A short course for graduate data science students who have never met design thinking: six short lessons of ten to twelve minutes each, an assignment done with Claude Code as a teammate, an AI tutor prompt, and a curated list of free sources.

**The site:** https://acatlin.github.io/pm_designthinking/

The course's argument, in one line: find the problem before you fit the model.

## What is here

| Path | What it is |
| --- | --- |
| `index.html` | Home page: the plan for before, during and after class |
| `lessons/` | Six lessons. Each has one win, cited sources, an exercise where you write before you see an answer, and a quiz |
| `assignment.html` | "A design sprint in a repo": one week, three real interviews, one tested prototype, a one-page product brief |
| `starter-kit/` | The folder students work in. Templates for every step, a rubric, an evidence-trail checker, and rules and skills that make Claude Code coach instead of doing the thinking |
| `tutor.html` | A prompt that turns an AI assistant into a Socratic tutor for a problem you provide |
| `resources.html` | The best free readings and videos, with a note on how far to trust each |
| `reference/` | A glossary and a one-page cheat sheet |
| `assets/`, `src/` | One shared stylesheet, and the TypeScript behind the quizzes and exercises |
| `MISSION.md`, `RESOURCES.md`, `NOTES.md`, `learning-records/` | The teaching workspace: why the course exists, its sources, and how to extend it |

Answer keys, the worked solution and the lecture deck are not in this repository.

## For students

Start at the site. The assignment page has the starter kit as a download; unzip it, open the folder in Claude Code, and read its `README.md`.

Three rules hold throughout:

1. The AI never plays a participant. Interviews are with real people.
2. You do the judging: the insight, the need, the chosen idea and what a test means.
3. Every claim in your brief traces back to something a person said or did.

## Building and testing

Needs Node 24 or later.

```sh
npm ci
npm run check        # type-check, build, unit and content tests, HTML validation, internal links
npm run serve        # the built site at http://localhost:4173
npm run check:links  # every external link (slow; run before a release)
```

The pages are plain HTML and also open straight from disk once `npm run build` has produced `assets/js/course.js`.

What the tests hold in place:

- every lesson states its one win, cites its sources, recommends a primary source, points to the tutor, ends with a quiz, and links to the glossary, the cheat sheet and its neighbours;
- every quiz question has four options with the same number of words and nearly the same length, so that formatting gives nothing away;
- the rubric on the assignment page matches the one in the starter kit;
- every internal link and anchor resolves.

GitHub Actions runs the same checks on each pull request and publishes the site from `main`.

## Adding a lesson

`NOTES.md` has the anatomy of a lesson, the voice, the glossary terms to keep to, and the examples that are reserved for the lecture and the assignment. Copy `lessons/0005-design-thinking-in-product-management.html` as the pattern.

## Sources

The course quotes and links to its sources and does not re-host them. Every source is listed on the [resources page](https://acatlin.github.io/pm_designthinking/resources.html), the main ones with a note on how far to trust them. The process and its vocabulary follow the Stanford d.school's *An Introduction to Design Thinking: Process Guide*.

The companies, memos and people in the examples are invented, and each page says so.

## Reuse

No open licence has been applied yet. Until one is, please link to the site rather than copying it. Quoted material belongs to its authors.
