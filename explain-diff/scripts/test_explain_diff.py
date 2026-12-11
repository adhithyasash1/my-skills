#!/usr/bin/env python3
"""Tests for scaffold.py and validate.py. Run: python3 -m unittest test_explain_diff.py"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import scaffold  # noqa: E402
import validate  # noqa: E402

TEMPLATE_TEXT = scaffold.TEMPLATE_PATH.read_text(encoding="utf-8")


def make_question(number: int) -> dict[str, object]:
    return {
        "question": f"Why does step {number} retry the request?",
        "correct": f"Because step {number} hit a timeout",
        "distractors": [
            {"text": f"Because step {number} got a 404", "why": "404s are not retried."},
            {"text": f"Because step {number} lost its cache"},
            {"text": f"Because step {number} was rate limited"},
        ],
        "explanation": "Only timeouts are retried.",
    }


def fill_template(quiz: object, code_html: str = "<pre><code>x = 1 &lt; 2</code></pre>") -> str:
    replacements = {
        "FILL:title": "Retry backoff",
        "FILL:meta": "Branch fix-retry, compared with main",
        "FILL:summary": "Retries now back off.",
        "<!-- FILL:background -->": "<p>The client calls the API.</p>",
        "<!-- FILL:intuition -->": "<p>Wait longer after each failure.</p>",
        "<!-- FILL:code -->": code_html,
        '"FILL:quiz"': json.dumps(quiz),
    }
    text = TEMPLATE_TEXT
    for marker, value in replacements.items():
        text = text.replace(marker, value)
    return text


def valid_quiz() -> list[dict[str, object]]:
    return [make_question(number) for number in range(1, 6)]


class ValidatePageTests(unittest.TestCase):
    def test_filled_template_passes(self) -> None:
        report = validate.validate_text(fill_template(valid_quiz()))
        self.assertEqual(report.errors, [])

    def test_unfilled_template_reports_every_marker(self) -> None:
        report = validate.validate_text(TEMPLATE_TEXT)
        marker_errors = [error for error in report.errors if "unfilled template marker" in error]
        self.assertEqual(len(marker_errors), 8)

    def test_external_script_is_an_error(self) -> None:
        page = fill_template(valid_quiz()).replace(
            "</head>", '<script src="https://cdn.example.com/x.js"></script></head>'
        )
        report = validate.validate_text(page)
        self.assertTrue(any("External asset" in error for error in report.errors))

    def test_link_to_external_page_is_allowed(self) -> None:
        code = '<p><a href="https://github.com/org/repo/pull/1">PR</a></p>'
        report = validate.validate_text(fill_template(valid_quiz(), code_html=code))
        self.assertEqual(report.errors, [])

    def test_unescaped_markup_inside_pre_is_an_error(self) -> None:
        code = "<pre><code><div>hello</div></code></pre>"
        report = validate.validate_text(fill_template(valid_quiz(), code_html=code))
        self.assertTrue(any("<div> inside <pre>" in error for error in report.errors))

    def test_ascii_box_diagram_is_an_error(self) -> None:
        code = "<pre>\u250c\u2500\u2500\u2510\n\u2514\u2500\u2500\u2518</pre>"
        report = validate.validate_text(fill_template(valid_quiz(), code_html=code))
        self.assertTrue(any("ASCII diagram" in error for error in report.errors))

    def test_missing_pre_whitespace_rule_is_an_error(self) -> None:
        page = fill_template(valid_quiz()).replace("pre { white-space: pre;", "pre {")
        report = validate.validate_text(page)
        self.assertTrue(any("white-space" in error for error in report.errors))

    def test_broken_fragment_link_is_an_error(self) -> None:
        code = '<p><a href="#nowhere">see</a></p>'
        report = validate.validate_text(fill_template(valid_quiz(), code_html=code))
        self.assertTrue(any('"#nowhere"' in error for error in report.errors))


class ValidateQuizTests(unittest.TestCase):
    def test_wrong_question_count_is_an_error(self) -> None:
        report = validate.validate_text(fill_template(valid_quiz()[:4]))
        self.assertTrue(any("exactly 5" in error for error in report.errors))

    def test_catch_all_option_is_an_error(self) -> None:
        quiz = valid_quiz()
        quiz[0]["correct"] = "All of the above"
        report = validate.validate_text(fill_template(quiz))
        self.assertTrue(any("banned catch-all" in error for error in report.errors))

    def test_too_few_distractors_is_an_error(self) -> None:
        quiz = valid_quiz()
        quiz[2]["distractors"] = [{"text": "Only one"}]
        report = validate.validate_text(fill_template(quiz))
        self.assertTrue(any("quiz[3].distractors" in error for error in report.errors))

    def test_long_correct_option_is_only_a_warning(self) -> None:
        quiz = valid_quiz()
        quiz[1]["correct"] = "Because the timeout handler in step two schedules a retry " * 2
        report = validate.validate_text(fill_template(quiz))
        self.assertEqual(report.errors, [])
        self.assertTrue(any("much longer" in warning for warning in report.warnings))

    def test_closing_script_tag_inside_quiz_json_is_an_error(self) -> None:
        quiz = valid_quiz()
        quiz[0]["explanation"] = "See </script> for details."
        report = validate.validate_text(fill_template(quiz))
        self.assertTrue(any("Quiz JSON does not parse" in error for error in report.errors))


class ScaffoldTests(unittest.TestCase):
    def test_creates_dated_copy_of_template(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = scaffold.scaffold(Path(directory), "retry-fix", date(2026, 11, 28))
            self.assertEqual(output.name, "2026-11-28-retry-fix.html")
            self.assertEqual(output.read_text(encoding="utf-8"), TEMPLATE_TEXT)

    def test_rejects_unsafe_slug(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(scaffold.ScaffoldError):
                scaffold.scaffold(Path(directory), "../escape", date(2026, 11, 28))

    def test_refuses_to_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            scaffold.scaffold(Path(directory), "retry-fix", date(2026, 11, 28))
            with self.assertRaises(scaffold.ScaffoldError):
                scaffold.scaffold(Path(directory), "retry-fix", date(2026, 11, 28))


if __name__ == "__main__":
    unittest.main()
