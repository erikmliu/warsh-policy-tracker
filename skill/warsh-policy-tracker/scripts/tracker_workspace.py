#!/usr/bin/env python3
"""Initialize or validate a Warsh Policy Tracker research workspace.

Uses only the Python standard library and never overwrites an existing file.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


CURRENT_ASSESSMENT = """---
document: current-assessment
updated: null
coverage_end: null
---

# Current Assessment

No assessment has been initialized.
"""

EVENT_INDEX = """---
document: event-index
updated: null
---

# Event Index

No qualifying events have been recorded.
"""

STATE_TEMPLATE = """version: 1
timezone: {timezone}
last_checked: null
coverage_end: null
sources: {{}}
"""

EMPTY_LIST = "[]\n"

REQUIRED_DIRS = ("Events", "Saved Reports", ".tracker")
REQUIRED_FILES = (
    "Current Assessment.md",
    "Event Index.md",
    ".tracker/state.yaml",
    ".tracker/follow-ups.yaml",
    ".tracker/candidates.yaml",
    ".tracker/sources.yaml",
)


def valid_timezone(value: str) -> bool:
    try:
        ZoneInfo(value)
    except ZoneInfoNotFoundError:
        return False
    return True


def write_new(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.write_text(content, encoding="utf-8")
    return True


def initialize(workspace: Path, timezone: str) -> int:
    if not valid_timezone(timezone):
        print(f"Invalid IANA timezone: {timezone}", file=sys.stderr)
        return 2

    workspace.mkdir(parents=True, exist_ok=True)
    for dirname in REQUIRED_DIRS:
        (workspace / dirname).mkdir(parents=True, exist_ok=True)

    files = {
        "Current Assessment.md": CURRENT_ASSESSMENT,
        "Event Index.md": EVENT_INDEX,
        ".tracker/state.yaml": STATE_TEMPLATE.format(timezone=timezone),
        ".tracker/follow-ups.yaml": EMPTY_LIST,
        ".tracker/candidates.yaml": EMPTY_LIST,
        ".tracker/sources.yaml": EMPTY_LIST,
    }
    created = []
    preserved = []
    for relative, content in files.items():
        target = workspace / relative
        (target.parent).mkdir(parents=True, exist_ok=True)
        (created if write_new(target, content) else preserved).append(relative)

    marker = workspace / ".tracker" / "initialized-at.txt"
    if not marker.exists():
        timestamp = datetime.now(ZoneInfo(timezone)).isoformat(timespec="seconds")
        write_new(marker, timestamp + "\n")
        created.append(".tracker/initialized-at.txt")

    print(f"Workspace: {workspace.resolve()}")
    print(f"Created: {len(created)}")
    if preserved:
        print(f"Preserved existing files: {len(preserved)}")
    return validate(workspace)


def validate(workspace: Path) -> int:
    errors: list[str] = []
    if not workspace.is_dir():
        errors.append("workspace directory does not exist")
    else:
        for dirname in REQUIRED_DIRS:
            if not (workspace / dirname).is_dir():
                errors.append(f"missing directory: {dirname}")
        for filename in REQUIRED_FILES:
            target = workspace / filename
            if not target.is_file():
                errors.append(f"missing file: {filename}")
            elif target.stat().st_size == 0:
                errors.append(f"empty file: {filename}")

        for markdown in ("Current Assessment.md", "Event Index.md"):
            target = workspace / markdown
            if target.is_file() and not target.read_text(encoding="utf-8").startswith("---\n"):
                errors.append(f"missing frontmatter: {markdown}")

    if errors:
        print("Workspace validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Workspace validation passed.")
    return 0


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    subparsers = result.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="create missing workspace files")
    init_parser.add_argument("--workspace", required=True, type=Path)
    init_parser.add_argument("--timezone", default="UTC")

    validate_parser = subparsers.add_parser("validate", help="check workspace structure")
    validate_parser.add_argument("--workspace", required=True, type=Path)
    return result


def main() -> int:
    args = parser().parse_args()
    if args.command == "init":
        return initialize(args.workspace, args.timezone)
    return validate(args.workspace)


if __name__ == "__main__":
    raise SystemExit(main())
