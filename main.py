#!/usr/bin/env python3
"""One-line excuse for the make.fun bounty
"It Works on My Machine: One Line Excuse".

Prints a single excuse line to /output/entry.txt.
Deterministic: the same line every run. Stdlib only, no network,
no reading anything outside the repo.
"""

import os

LINE = (
    "It worked on my machine because production was missing the one "
    "env var I set at 3 a.m. and never wrote down \u2014 DATABASE_URL "
    "pointed at my laptop."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
