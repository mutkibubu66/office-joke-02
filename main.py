#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun program/v1 entry.

Writes exactly one line to /output/entry.txt: a joke about a manager's
"quick sync" called to discuss why meetings run long — which itself runs
long, so now the team needs a sync about the sync. Pure standard
library, deterministic, no network.
"""

import os

LINE = (
    "My manager booked a 'quick sync' about why our meetings run long "
    "\u2014 it ran over, so now we need a sync about the sync."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
