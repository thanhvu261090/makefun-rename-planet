#!/usr/bin/env python3
"""Rename the Planet — make.fun bounty entry.

Validates the one-line entry against the bounty gate (under 200
characters, a single line) and writes it to /output/entry.txt,
then reads it back to confirm it matches exactly.

Python 3 standard library only. No network, no third-party imports.
"""

import os

ENTRY = (
    "Rename Mars 'The Suburbs' — red, dusty, and everyone's been "
    "promising to move there for decades, yet nobody ever actually does."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not ENTRY.strip():
        raise SystemExit("entry must not be empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if len(ENTRY) >= MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, limit is under %d" % (len(ENTRY), MAX_CHARS)
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != ENTRY:
        raise SystemExit("verification failed: /output/entry.txt does not match")

    print("OK: entry written to %s (%d characters)" % (OUTPUT_PATH, len(ENTRY)))


if __name__ == "__main__":
    main()
