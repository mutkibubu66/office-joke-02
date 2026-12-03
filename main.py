#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun program/v1 entry.

Writes exactly one line to /output/entry.txt: a joke about a manager's
"quick sync" called to discuss why meetings run long — which itself runs
long, so now the team needs a sync about the sync. Pure standard
library, deterministic, no network.
"""

import os
import sys

LINE = (
    "My manager booked a 'quick sync' about why our meetings run long "
    "\u2014 it ran over, so now we need a sync about the sync."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Gate: 1-200 characters, a single line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("joke must not be blank")
    if len(text) > 200:
        raise ValueError(f"joke is {len(text)} chars, over the 200 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)", file=sys.stderr)


if __name__ == "__main__":
    main()
