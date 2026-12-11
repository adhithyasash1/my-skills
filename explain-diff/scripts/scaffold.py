#!/usr/bin/env python3
"""Copy the explain-diff template to a dated file and print its path.

Usage: python3 scaffold.py <slug> [--dir DIRECTORY]
Default directory: ~/explanations. File name: YYYY-MM-DD-<slug>.html
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from datetime import date
from pathlib import Path

SLUG_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_SLUG_LENGTH = 60
DEFAULT_DIRECTORY = Path.home() / "explanations"
TEMPLATE_PATH = Path(__file__).resolve().parent.parent / "assets" / "template.html"


class ScaffoldError(Exception):
    """Raised when the output file cannot be created safely."""


def build_output_path(directory: Path, slug: str, today: date) -> Path:
    if len(slug) > MAX_SLUG_LENGTH or not SLUG_PATTERN.match(slug):
        raise ScaffoldError(
            f'Invalid slug "{slug}". Use lowercase letters, digits, and single hyphens '
            f"(max {MAX_SLUG_LENGTH} chars), for example: retry-backoff-fix."
        )
    return directory.expanduser() / f"{today.isoformat()}-{slug}.html"


def scaffold(directory: Path, slug: str, today: date, template: Path = TEMPLATE_PATH) -> Path:
    output = build_output_path(directory, slug, today)
    if output.exists():
        raise ScaffoldError(f"{output} already exists. Pick another slug, for example {slug}-v2.")
    if not template.is_file():
        raise ScaffoldError(f"Template missing at {template}. Reinstall the explain-diff skill.")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(template, output)
    return output


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Create a dated explain-diff page.")
    parser.add_argument("slug", help="short kebab-case name for the change")
    parser.add_argument("--dir", type=Path, default=DEFAULT_DIRECTORY, help="output directory")
    arguments = parser.parse_args(argv)
    try:
        output = scaffold(arguments.dir, arguments.slug, date.today())
    except ScaffoldError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
