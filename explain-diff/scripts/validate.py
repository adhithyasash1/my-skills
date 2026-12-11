#!/usr/bin/env python3
"""Validate an explain-diff HTML page. Prints OK or a list of problems.

Usage: python3 validate.py <path-to-html>
Exit code 0 when there are no errors (warnings allowed), 1 otherwise.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

REQUIRED_SECTION_IDS: tuple[str, ...] = ("background", "intuition", "code", "quiz")
QUIZ_SIZE = 5
MIN_DISTRACTORS = 2
MAX_DISTRACTORS = 3
# The correct option should not stand out by length; 1.6x the mean distractor
# length is loose enough for natural variation and catches obvious giveaways.
LENGTH_GIVEAWAY_RATIO = 1.6
BANNED_OPTION_PHRASES: tuple[str, ...] = ("all of the above", "none of the above")
TAGS_ALLOWED_IN_PRE: frozenset[str] = frozenset(
    {"code", "span", "mark", "b", "strong", "em", "i", "a", "br"}
)
ASSET_ATTRIBUTES: dict[str, str] = {
    "script": "src",
    "link": "href",
    "img": "src",
    "iframe": "src",
    "video": "src",
    "audio": "src",
    "source": "src",
    "embed": "src",
    "object": "data",
}
BOX_DRAWING = re.compile(r"[\u2500-\u257f]")
REMOTE_URL = re.compile(r"^\s*(https?:)?//", re.IGNORECASE)
CSS_REMOTE = re.compile(r"(@import|url\(\s*['\"]?(https?:)?//)", re.IGNORECASE)
PRE_WHITESPACE_RULE = re.compile(
    r"(^|[\s},])pre\s*(,[^{]*)?\{[^}]*white-space\s*:\s*pre(-wrap)?\b", re.IGNORECASE
)


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


@dataclass
class Distractor:
    text: str
    why: str


@dataclass
class QuizItem:
    question: str
    correct: str
    distractors: list[Distractor]
    explanation: str


class PageScanner(HTMLParser):
    """Collects the facts the checks need in one pass over the document."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.fragment_links: set[str] = set()
        self.remote_assets: list[str] = []
        self.pre_problems: list[str] = []
        self.style_text: list[str] = []
        self.quiz_json: str | None = None
        self._pre_depth = 0
        self._in_style = False
        self._in_quiz_script = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = {name: value or "" for name, value in attrs}
        self._record_ids_and_links(attributes)
        self._record_remote_asset(tag, attributes)
        self._record_pre_tag(tag)
        if tag == "style":
            self._in_style = True
        if tag == "script" and attributes.get("id") == "quiz-data":
            self._in_quiz_script = True
            self.quiz_json = ""

    def handle_endtag(self, tag: str) -> None:
        if tag == "pre" and self._pre_depth > 0:
            self._pre_depth -= 1
        if tag == "style":
            self._in_style = False
        if tag == "script":
            self._in_quiz_script = False

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self.style_text.append(data)
        if self._in_quiz_script and self.quiz_json is not None:
            self.quiz_json += data
        if self._pre_depth > 0 and BOX_DRAWING.search(data):
            line, _ = self.getpos()
            self.pre_problems.append(
                f"line {line}: box-drawing characters inside <pre> look like an ASCII "
                "diagram. Rebuild it with the .flow, .compare, or .cards HTML patterns."
            )

    def _record_ids_and_links(self, attributes: dict[str, str]) -> None:
        if attributes.get("id"):
            self.ids.add(attributes["id"])
        href = attributes.get("href", "")
        if href.startswith("#") and len(href) > 1:
            self.fragment_links.add(href[1:])

    def _record_remote_asset(self, tag: str, attributes: dict[str, str]) -> None:
        attribute = ASSET_ATTRIBUTES.get(tag)
        if attribute is None:
            return
        value = attributes.get(attribute, "")
        if REMOTE_URL.match(value):
            line, _ = self.getpos()
            self.remote_assets.append(f"line {line}: <{tag} {attribute}=\"{value}\">")

    def _record_pre_tag(self, tag: str) -> None:
        if self._pre_depth > 0 and tag not in TAGS_ALLOWED_IN_PRE:
            line, _ = self.getpos()
            self.pre_problems.append(
                f"line {line}: <{tag}> inside <pre> is markup, not code. Escape code "
                "text: & as &amp;, < as &lt;, > as &gt;."
            )
        if tag == "pre":
            self._pre_depth += 1


def check_shell(text: str, report: Report) -> None:
    if not text.lstrip().lower().startswith("<!doctype html>"):
        report.errors.append("Missing <!doctype html> at the top of the file.")
    if "</html>" not in text.lower():
        report.errors.append("Missing closing </html>. The file looks truncated.")


def check_placeholders(text: str, report: Report) -> None:
    for number, line in enumerate(text.splitlines(), start=1):
        if "FILL:" in line:
            report.errors.append(
                f"line {number}: unfilled template marker: {line.strip()[:80]}"
            )


def check_sections(scanner: PageScanner, report: Report) -> None:
    for section_id in REQUIRED_SECTION_IDS:
        if section_id not in scanner.ids:
            report.errors.append(f'Missing required section id="{section_id}".')
        if section_id not in scanner.fragment_links:
            report.errors.append(f'Table of contents has no link to "#{section_id}".')
    for target in sorted(scanner.fragment_links - scanner.ids):
        report.errors.append(f'Link "#{target}" points to no element id.')


def check_assets(scanner: PageScanner, report: Report) -> None:
    for asset in scanner.remote_assets:
        report.errors.append(f"External asset dependency (page must work offline): {asset}")
    styles = "\n".join(scanner.style_text)
    if CSS_REMOTE.search(styles):
        report.errors.append("CSS loads a remote resource (@import or url(http...)).")
    if not PRE_WHITESPACE_RULE.search(styles):
        report.errors.append(
            "No CSS rule gives `pre` white-space: pre or pre-wrap. "
            "Code blocks would collapse to one line."
        )


def check_code_blocks(scanner: PageScanner, report: Report) -> None:
    report.errors.extend(scanner.pre_problems)


def _require_text(value: object, label: str, report: Report) -> str:
    if isinstance(value, str) and value.strip():
        return value
    report.errors.append(f"{label} must be a non-empty string.")
    return ""


def _parse_distractors(value: object, label: str, report: Report) -> list[Distractor]:
    if not isinstance(value, list) or not MIN_DISTRACTORS <= len(value) <= MAX_DISTRACTORS:
        report.errors.append(
            f"{label}.distractors must be a list of {MIN_DISTRACTORS}-{MAX_DISTRACTORS} items."
        )
        return []
    distractors: list[Distractor] = []
    for index, entry in enumerate(value, start=1):
        if not isinstance(entry, dict):
            report.errors.append(f'{label}.distractors[{index}] must be an object with "text".')
            continue
        text = _require_text(entry.get("text"), f"{label}.distractors[{index}].text", report)
        why = entry.get("why", "")
        distractors.append(Distractor(text=text, why=why if isinstance(why, str) else ""))
    return distractors


def parse_quiz_item(value: object, label: str, report: Report) -> QuizItem | None:
    if not isinstance(value, dict):
        report.errors.append(f"{label} must be an object.")
        return None
    return QuizItem(
        question=_require_text(value.get("question"), f"{label}.question", report),
        correct=_require_text(value.get("correct"), f"{label}.correct", report),
        distractors=_parse_distractors(value.get("distractors"), label, report),
        explanation=_require_text(value.get("explanation"), f"{label}.explanation", report),
    )


def check_quiz_item_quality(item: QuizItem, label: str, report: Report) -> None:
    options = [item.correct] + [distractor.text for distractor in item.distractors]
    for option in options:
        if any(phrase in option.lower() for phrase in BANNED_OPTION_PHRASES):
            report.errors.append(f'{label}: option "{option[:60]}" uses a banned catch-all phrase.')
    lowered = [option.strip().lower() for option in options]
    if len(set(lowered)) != len(lowered):
        report.errors.append(f"{label}: two options have the same text.")
    distractor_lengths = [len(entry.text) for entry in item.distractors if entry.text]
    if distractor_lengths and item.correct:
        mean_length = sum(distractor_lengths) / len(distractor_lengths)
        if len(item.correct) > LENGTH_GIVEAWAY_RATIO * mean_length:
            report.warnings.append(
                f"{label}: the correct option is much longer than the distractors "
                f"({len(item.correct)} vs mean {mean_length:.0f} chars). Even them out."
            )


def check_quiz(quiz_json: str | None, report: Report) -> None:
    if quiz_json is None:
        report.errors.append('Missing <script type="application/json" id="quiz-data">.')
        return
    try:
        data: object = json.loads(quiz_json)
    except json.JSONDecodeError as error:
        report.errors.append(
            f"Quiz JSON does not parse ({error.msg} at char {error.pos}). "
            'Escape "</" as "<\\/" inside strings.'
        )
        return
    if not isinstance(data, list) or len(data) != QUIZ_SIZE:
        report.errors.append(f"Quiz JSON must be a list of exactly {QUIZ_SIZE} questions.")
        return
    for index, value in enumerate(data, start=1):
        label = f"quiz[{index}]"
        item = parse_quiz_item(value, label, report)
        if item is not None:
            check_quiz_item_quality(item, label, report)


def validate_text(text: str) -> Report:
    report = Report()
    scanner = PageScanner()
    scanner.feed(text)
    scanner.close()
    check_shell(text, report)
    check_placeholders(text, report)
    check_sections(scanner, report)
    check_assets(scanner, report)
    check_code_blocks(scanner, report)
    check_quiz(scanner.quiz_json, report)
    return report


def format_report(report: Report) -> str:
    lines = [f"ERROR: {error}" for error in report.errors]
    lines += [f"WARNING: {warning}" for warning in report.warnings]
    lines.append(f"FAILED: {len(report.errors)} error(s)" if report.errors else "OK")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("Usage: python3 validate.py <path-to-html>", file=sys.stderr)
        return 2
    path = Path(argv[0]).expanduser()
    if not path.is_file():
        print(f"ERROR: file not found: {path}. Run scaffold.py first.", file=sys.stderr)
        return 1
    report = validate_text(path.read_text(encoding="utf-8"))
    print(format_report(report))
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
