#!/usr/bin/env python3
"""Entry for the make.fun One-Line Office Joke Laugh-Off (program/v1).

Runs with Python 3.13 standard library only: no imports beyond the
standard library, no network, deterministic output. It writes exactly one
joke line to /output/entry.txt and prints it to stdout.

The joke: a manager calls a "quick sync" to talk about why meetings run
long. The sync itself runs over. Now the team needs a sync about the
sync. One line, no setup, no punchline delay.
"""

import os
import sys

JOKE = (
    "My manager booked a 'quick sync' about why our meetings run long "
    "\u2014 it ran over, so now we need a sync about the sync."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Single-line gate: 1-200 characters, one line, not blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; allowed range is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    print(JOKE)
    print("wrote %d characters to %s" % (len(JOKE), OUTPUT_PATH), file=sys.stderr)


if __name__ == "__main__":
    main()
