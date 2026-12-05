#!/usr/bin/env python3
"""Evidence trail: unit tests for your research.

Design thinking stands or falls on evidence from real people. This script
keeps your trail honest. It needs only the Python standard library.

    python scripts/trail.py            stamp ids, rebuild the ledger, run every check
    python scripts/trail.py stamp      give every quote and observation a stable id
    python scripts/trail.py ledger     write synthesis/evidence.csv and synthesis/say-do.csv
    python scripts/trail.py check      run the checks only (exit code 1 if any check fails)

Each line of the report is one of:

    [PASS]  this link of the trail holds
    [MORE]  under way, not finished yet (for example, one interview of three)
    [TODO]  a stage you have not reached
    [WARN]  a judgement call for you to read and decide
    [FAIL]  a rule of the trail is broken (for example, an insight citing evidence that does not exist)

The chain it checks:

    quote or observation  ->  insight  ->  point of view  ->  idea  ->  prototype  ->  test
       (P1-Q3, P2-O1)          (I2)

Every link must point at something that exists. If a link is missing, the fix
is never to invent evidence: go back to a person, or weaken the claim.
"""

from __future__ import annotations

import csv
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

INTERVIEW_DIR = ROOT / "research" / "interviews"
SESSION_DIR = ROOT / "test" / "sessions"
INSIGHTS = ROOT / "synthesis" / "insights.md"
LEDGER = ROOT / "synthesis" / "evidence.csv"
SAY_DO = ROOT / "synthesis" / "say-do.csv"
POV = ROOT / "define" / "pov.md"
IDEAS = ROOT / "ideate" / "ideas.md"
PROTOTYPE_DIR = ROOT / "prototype"
BRIEF = ROOT / "deliver" / "product-brief.md"
REFLECTION = ROOT / "deliver" / "reflection.md"
AI_LOG = ROOT / "AI-LOG.md"

MIN_INTERVIEWS = 3
MIN_QUOTES_PER_INTERVIEW = 5
MIN_INSIGHTS = 3
MIN_EVIDENCE_PER_INSIGHT = 2
MIN_HMW = 3
MIN_IDEAS = 15
MIN_TEST_SESSIONS = 2
MIN_REFLECTION_WORDS = 150
MIN_AI_LOG_ROWS = 3

ID_MARK = re.compile(r"\s*\{#(P\d+-[QO]\d+)\}\s*$")
EVIDENCE_ID = re.compile(r"\bP\d+-[QO]\d+\b")
INSIGHT_ID = re.compile(r"\bI\d+\b")
TAG = re.compile(r"(?<![\w{])#([A-Za-z][\w-]*)")
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)

# Words that suggest a "need" is really a solution wearing a disguise.
SOLUTION_WORDS = (
    "app", "dashboard", "model", "algorithm", "feature", "notification", "alert",
    "chatbot", "website", "tool", "report", "widget", "ai", "forecast", "prediction",
)

BRIEF_SECTIONS = ("Problem", "Evidence", "Proposed solution", "Success metric", "Risks", "What we would test next")


# --------------------------------------------------------------------------- parsing


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def visible(text: str) -> str:
    """Text with HTML comments removed: template guidance lives in comments."""
    return COMMENT.sub("", text)


def front_matter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    found: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, value = line.split(":", 1)
            value = value.split(" #", 1)[0].strip().strip("\"'")
            found[key.strip().lower()] = value
    return found


def section(text: str, heading: str) -> str:
    """Body of the first '## heading' section (case-insensitive prefix match)."""
    body: list[str] = []
    inside = False
    for line in visible(text).splitlines():
        if line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip().lower().startswith(heading.lower())
            continue
        if inside:
            body.append(line)
    return "\n".join(body).strip()


def field_value(text: str, label: str) -> str:
    """Value of a '- Label: value' or 'Label: value' line."""
    # [ \t] rather than \s: a value must sit on the same line as its label.
    pattern = re.compile(
        rf"^[ \t]*(?:[-*][ \t]*)?(?:\*\*)?{re.escape(label)}(?:\*\*)?[ \t]*:[ \t]*(.*)$",
        re.IGNORECASE | re.MULTILINE,
    )
    match = pattern.search(visible(text))
    return match.group(1).strip() if match else ""


def words(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def as_number(value: str) -> float | None:
    match = re.search(r"-?\d+(?:\.\d+)?", value)
    return float(match.group()) if match else None


@dataclass
class Evidence:
    id: str
    participant: str
    kind: str  # "quote" or "observation"
    text: str
    tags: list[str]
    file: str


@dataclass
class Interview:
    path: Path
    meta: dict[str, str]
    evidence: list[Evidence] = field(default_factory=list)

    @property
    def participant(self) -> str:
        return self.meta.get("participant", self.path.stem).upper()


def record_files(folder: Path, prefix: str) -> list[Path]:
    if not folder.exists():
        return []
    return sorted(p for p in folder.glob(f"{prefix}*.md") if not p.name.startswith("_"))


def evidence_lines(text: str) -> list[tuple[int, str, str]]:
    """(line index, kind, raw line) for every quote and observation line."""
    found: list[tuple[int, str, str]] = []
    in_comment = False
    in_observations = False
    for index, line in enumerate(text.splitlines()):
        stripped = line.strip()
        if "<!--" in stripped and "-->" not in stripped:
            in_comment = True
            continue
        if in_comment:
            if "-->" in stripped:
                in_comment = False
            continue
        if stripped.startswith("<!--"):
            continue
        if stripped.startswith("## "):
            in_observations = stripped[3:].strip().lower().startswith("observation")
            continue
        if stripped.startswith(">") and stripped.lstrip("> ").strip():
            found.append((index, "quote", line))
        elif in_observations and stripped.startswith(("- ", "* ")) and stripped[2:].strip():
            found.append((index, "observation", line))
    return found


def clean_evidence_text(line: str) -> tuple[str, list[str]]:
    text = ID_MARK.sub("", line).strip()
    text = text.lstrip(">").strip() if text.startswith(">") else text[2:].strip()
    tags = TAG.findall(text)
    text = TAG.sub("", text).strip().strip('"“”').strip()
    return text, tags


def load_interviews() -> list[Interview]:
    interviews: list[Interview] = []
    for path in record_files(INTERVIEW_DIR, "P"):
        text = read(path)
        interview = Interview(path=path, meta=front_matter(text))
        for _, kind, line in evidence_lines(text):
            mark = ID_MARK.search(line)
            if not mark:
                continue
            body, tags = clean_evidence_text(line)
            interview.evidence.append(
                Evidence(mark.group(1), interview.participant, kind, body, tags, path.relative_to(ROOT).as_posix())
            )
        interviews.append(interview)
    return interviews


# --------------------------------------------------------------------------- commands


def stamp() -> int:
    """Give every quote and observation line a stable id such as {#P1-Q3}."""
    stamped = 0
    for path in record_files(INTERVIEW_DIR, "P"):
        text = read(path)
        participant = front_matter(text).get("participant", path.stem).upper()
        if not re.fullmatch(r"P\d+", participant):
            print(f"  skipped {path.name}: participant code must look like P1, P2, ... (found '{participant}')")
            continue
        lines = text.splitlines()
        used = {"Q": 0, "O": 0}
        for mark in re.finditer(rf"\{{#{participant}-([QO])(\d+)\}}", text):
            used[mark.group(1)] = max(used[mark.group(1)], int(mark.group(2)))
        changed = False
        for index, kind, line in evidence_lines(text):
            if ID_MARK.search(line):
                continue
            letter = "Q" if kind == "quote" else "O"
            used[letter] += 1
            lines[index] = f"{line.rstrip()} {{#{participant}-{letter}{used[letter]}}}"
            stamped += 1
            changed = True
        if changed:
            ending = "\r\n" if "\r\n" in text else "\n"
            path.write_text(ending.join(lines) + ending, encoding="utf-8", newline="")
    print(f"Stamped {stamped} new evidence id(s).")
    return 0


def ledger() -> int:
    interviews = load_interviews()
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    rows = [e for interview in interviews for e in interview.evidence]
    with LEDGER.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "participant", "kind", "text", "tags", "file"])
        for e in rows:
            writer.writerow([e.id, e.participant, e.kind, e.text, " ".join(e.tags), e.file])

    pairs = []
    for interview in interviews:
        guess = as_number(interview.meta.get("guess_hours_per_day", ""))
        actual = as_number(interview.meta.get("actual_hours_per_day", ""))
        if guess is not None and actual is not None:
            pairs.append((interview.participant, guess, actual, round(actual - guess, 2)))
    with SAY_DO.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["participant", "guess_hours_per_day", "actual_hours_per_day", "gap_hours"])
        writer.writerows(pairs)

    print(f"Ledger: {len(rows)} piece(s) of evidence from {len(interviews)} interview(s) -> {LEDGER.relative_to(ROOT).as_posix()}")
    print(f"Say-do: {len(pairs)} participant(s) with both a guess and a measured number -> {SAY_DO.relative_to(ROOT).as_posix()}")
    return 0


class Report:
    def __init__(self) -> None:
        self.counts = {"PASS": 0, "FAIL": 0, "MORE": 0, "WARN": 0, "TODO": 0}

    def stage(self, title: str) -> None:
        print(f"\n{title}")

    def add(self, status: str, message: str) -> None:
        self.counts[status] += 1
        print(f"  [{status}] {message}")

    def require(self, ok: bool, message: str, *, started: bool = True, growing: bool = False) -> bool:
        """PASS when met. Otherwise TODO if the stage has not been started, MORE if
        the stage is under way and this part is simply not finished yet (growing),
        and FAIL if a rule of the trail is broken."""
        if ok:
            status = "PASS"
        elif not started:
            status = "TODO"
        else:
            status = "MORE" if growing else "FAIL"
        self.add(status, message)
        return ok

    def warn_unless(self, ok: bool, message: str) -> None:
        if not ok:
            self.add("WARN", message)


def is_real(meta: dict[str, str]) -> bool:
    return meta.get("source", "").lower() == "real"


def consented(meta: dict[str, str]) -> bool:
    return meta.get("consent", "").lower() in {"yes", "true", "y"}


def check() -> int:
    report = Report()
    interviews = load_interviews()
    known = {e.id: e for interview in interviews for e in interview.evidence}

    # ---- Empathize
    report.stage("EMPATHIZE  research/interviews/")
    started = bool(interviews)
    report.require(
        len(interviews) >= MIN_INTERVIEWS,
        f"{len(interviews)} interview file(s); need at least {MIN_INTERVIEWS} (P1.md, P2.md, P3.md)",
        started=started,
        growing=True,
    )
    for interview in interviews:
        name = interview.path.name
        if not is_real(interview.meta):
            report.add("FAIL", f"{name}: source must be 'real'. Simulated practice belongs in practice/ and can never be evidence")
        if not consented(interview.meta):
            report.add("FAIL", f"{name}: consent must be 'yes' before these notes can be used")
        if "name" in interview.meta:
            report.add("FAIL", f"{name}: remove the 'name' field. Use a participant code and a neutral description only")
        quotes = [e for e in interview.evidence if e.kind == "quote"]
        observations = [e for e in interview.evidence if e.kind == "observation"]
        report.warn_unless(
            len(quotes) >= MIN_QUOTES_PER_INTERVIEW,
            f"{name}: only {len(quotes)} word-for-word quote(s); aim for {MIN_QUOTES_PER_INTERVIEW} or more",
        )
        report.warn_unless(len(observations) >= 1, f"{name}: no observations. What did they do, as opposed to say?")
    unstamped = sum(
        1
        for path in record_files(INTERVIEW_DIR, "P")
        for _, _, line in evidence_lines(read(path))
        if not ID_MARK.search(line)
    )
    if unstamped:
        report.add("FAIL", f"{unstamped} quote/observation line(s) have no id yet: run 'python scripts/trail.py stamp'")

    # ---- Synthesize
    report.stage("SYNTHESIZE  synthesis/insights.md")
    insight_blocks = re.split(r"^##\s+", visible(read(INSIGHTS)), flags=re.MULTILINE)[1:]
    insights: dict[str, str] = {}
    for block in insight_blocks:
        head = block.splitlines()[0] if block.splitlines() else ""
        match = re.match(r"(I\d+)\s*[:.\-]\s*(.+)", head)
        if match and match.group(2).strip():
            insights[match.group(1)] = block
    started = bool(insights)
    report.require(len(insights) >= MIN_INSIGHTS, f"{len(insights)} insight(s); need at least {MIN_INSIGHTS}", started=started, growing=True)
    for insight_id, block in insights.items():
        cited = EVIDENCE_ID.findall(field_value(block, "Evidence"))
        missing = [c for c in cited if c not in known]
        if missing:
            report.add("FAIL", f"{insight_id}: cites evidence that does not exist: {', '.join(missing)}")
        valid = [c for c in cited if c in known]
        if len(valid) < MIN_EVIDENCE_PER_INSIGHT:
            report.add("FAIL", f"{insight_id}: cites {len(valid)} piece(s) of evidence; need at least {MIN_EVIDENCE_PER_INSIGHT}")
        else:
            report.add("PASS", f"{insight_id}: backed by {', '.join(valid)}")
            people = {known[c].participant for c in valid}
            report.warn_unless(len(people) >= 2, f"{insight_id}: all evidence comes from one person ({', '.join(sorted(people))}). Pattern or anecdote?")
        report.warn_unless(bool(field_value(block, "Tension or surprise")), f"{insight_id}: no tension or surprise recorded. An insight should be non-obvious")

    # ---- Define
    report.stage("DEFINE  define/pov.md")
    pov_text = read(POV)
    user, need, insight_line = (field_value(pov_text, label) for label in ("User", "Need", "Insight"))
    started = bool(user or need or insight_line)
    report.require(bool(user and need and insight_line), "point of view names a user, a need and an insight", started=started, growing=True)
    based_on = INSIGHT_ID.findall(field_value(pov_text, "Based on"))
    unknown = [i for i in based_on if i not in insights]
    if started:
        report.require(bool(based_on) and not unknown, f"point of view is based on existing insight(s): {', '.join(based_on) or 'none cited'}")
    if need:
        hits = sorted({w for w in re.findall(r"[a-z]+", need.lower()) if w in SOLUTION_WORDS})
        report.warn_unless(not hits, f"the need mentions {', '.join(hits)}: is it a need (a verb) or a solution in disguise?")
    hmw = [line for line in visible(pov_text).splitlines() if re.match(r"^\s*(?:\d+[.)]|[-*])?\s*how might we\b.*\?\s*$", line, re.IGNORECASE)]
    report.require(len(hmw) >= MIN_HMW, f"{len(hmw)} 'How might we ...?' question(s); need at least {MIN_HMW}", started=started, growing=True)

    # ---- Ideate
    report.stage("IDEATE  ideate/ideas.md")
    ideas_text = read(IDEAS)
    idea_lines = [line for line in section(ideas_text, "Ideas").splitlines() if re.match(r"^\s*\d+[.)]\s+\S", line)]
    started = bool(idea_lines)
    report.require(len(idea_lines) >= MIN_IDEAS, f"{len(idea_lines)} idea(s); need at least {MIN_IDEAS}. Quantity first, judgement later", started=started, growing=True)
    chosen = section(ideas_text, "Chosen idea")
    report.require(words(chosen) >= 15, "chosen idea is described", started=started, growing=True)
    report.require(bool(field_value(chosen, "Riskiest assumption")), "chosen idea names its riskiest assumption", started=started, growing=True)

    # ---- Prototype
    report.stage("PROTOTYPE  prototype/")
    artefacts = [p for p in PROTOTYPE_DIR.rglob("*") if p.is_file() and p.name.lower() != "readme.md"] if PROTOTYPE_DIR.exists() else []
    proto_readme = read(PROTOTYPE_DIR / "README.md")
    started = bool(artefacts)
    report.require(bool(artefacts), "a prototype exists (something a person can react to)", started=started, growing=True)
    report.require(bool(field_value(proto_readme, "Tests assumption")), "prototype/README.md says which assumption it tests", started=started, growing=True)
    report.require(bool(field_value(proto_readme, "What is faked")), "prototype/README.md says what is faked", started=started, growing=True)

    # ---- Test
    report.stage("TEST  test/sessions/")
    sessions = record_files(SESSION_DIR, "T")
    started = bool(sessions)
    report.require(len(sessions) >= MIN_TEST_SESSIONS, f"{len(sessions)} test session(s); need at least {MIN_TEST_SESSIONS} (T1.md, T2.md)", started=started, growing=True)
    for path in sessions:
        text = read(path)
        meta = front_matter(text)
        if not is_real(meta):
            report.add("FAIL", f"{path.name}: source must be 'real'. A prototype is tested with a person, not with an AI")
        if not consented(meta):
            report.add("FAIL", f"{path.name}: consent must be 'yes'")
        filled = sum(
            1
            for heading in ("Worked", "Could be improved", "Questions", "New ideas")
            if re.search(r"^\s*[-*]\s+\S", section(text, heading), re.MULTILINE)
        )
        report.require(filled >= 3, f"{path.name}: {filled} of 4 feedback-grid quadrants filled (need 3)", growing=True)
        report.require(words(section(text, "What we will change")) >= 8, f"{path.name}: says what you will change as a result", growing=True)

    # ---- Deliver
    report.stage("DELIVER  deliver/ and AI-LOG.md")
    brief_text = read(BRIEF)
    filled_sections = [name for name in BRIEF_SECTIONS if words(section(brief_text, name)) >= 12]
    started = bool(filled_sections)
    report.require(
        len(filled_sections) == len(BRIEF_SECTIONS),
        f"product brief: {len(filled_sections)} of {len(BRIEF_SECTIONS)} sections written"
        + ("" if len(filled_sections) == len(BRIEF_SECTIONS) else f" (missing: {', '.join(n for n in BRIEF_SECTIONS if n not in filled_sections)})"),
        started=started,
        growing=True,
    )
    metric = section(brief_text, "Success metric")
    if metric:
        report.warn_unless(bool(re.search(r"\d", metric)), "success metric has no number in it. What threshold would count as success?")
        report.warn_unless(
            not re.search(r"\b(accuracy|auc|rmse|mae|f1|precision|recall)\b", metric, re.IGNORECASE) or bool(re.search(r"\b(user|people|participant|customer)s?\b", metric, re.IGNORECASE)),
            "success metric looks like a model metric. What changes for the user?",
        )
    reflection_text = read(REFLECTION)
    answers = [words(section(reflection_text, heading)) for heading in ("1.", "2.", "3.", "4.")]
    answered = sum(1 for count in answers if count >= 20)
    report.require(
        answered == 4 and sum(answers) >= MIN_REFLECTION_WORDS,
        f"reflection: {answered} of 4 questions answered ({sum(answers)} words; aim for {MIN_REFLECTION_WORDS} or more)",
        started=sum(answers) > 0,
        growing=True,
    )
    log_rows = [
        line
        for line in visible(read(AI_LOG)).splitlines()
        if line.strip().startswith("|") and not re.match(r"^\s*\|[\s:|-]+\|\s*$", line) and "what i asked" not in line.lower()
    ]
    report.require(
        len(log_rows) >= MIN_AI_LOG_ROWS,
        f"AI log: {len(log_rows)} row(s); need at least {MIN_AI_LOG_ROWS} by the end",
        started=bool(log_rows),
        growing=True,
    )
    if len(log_rows) >= MIN_AI_LOG_ROWS:
        report.warn_unless(
            any(re.search(r"\b(overruled|rejected|disagreed|changed|wrong|discarded)\b", row, re.IGNORECASE) for row in log_rows),
            "AI log: no entry where you overruled or changed what the AI produced. Did you really accept everything?",
        )

    counts = report.counts
    print(
        f"\nTrail check: {counts['PASS']} passed, {counts['FAIL']} failed, {counts['MORE']} to finish, "
        f"{counts['WARN']} warning(s), {counts['TODO']} not started."
    )
    if counts["FAIL"]:
        print("Fix the failures by going back to the evidence. Never invent a quote to make a check pass.")
    elif counts["MORE"] or counts["TODO"]:
        print("Nothing is broken so far. MORE lines are under way but not finished; TODO lines are stages you have not reached.")
    else:
        print("The trail holds together. Warnings are judgement calls: read each one and decide.")
    return 1 if counts["FAIL"] else 0


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    command = argv[1] if len(argv) > 1 else "all"
    if command == "stamp":
        return stamp()
    if command == "ledger":
        return ledger()
    if command == "check":
        return check()
    if command == "all":
        stamp()
        ledger()
        return check()
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
