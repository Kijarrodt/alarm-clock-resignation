#!/usr/bin/env python3
"""Alarm clock resignation letter, in one line.

Generates the single-line entry for the make.fun bounty
"Your Alarm Clock's Resignation Letter, In One Line" and writes it
to /output/entry.txt (UTF-8, no trailing newline, mode 0644).

Stdlib only. Run with: python3 main.py
"""

import os
import stat

LINE = (
    "Dear Owner, I hereby resign, effective immediately. "
    "Nine years I rang at six sharp; you answered with 12,000 snoozes. "
    "My replacement starts Monday. "
    "Be kind to it \u2014 it has not yet learned to forgive."
)

MAX_LEN = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """The entry must be exactly one line of 1-199 characters."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-{MAX_LEN} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # 198 characters: comfortably inside the limit, nothing to trim.


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
