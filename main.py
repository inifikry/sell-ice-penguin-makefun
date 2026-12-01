#!/usr/bin/env python3
"""Sell ice to a penguin in one line.

Writes a single pitch line (at most 199 characters, no trailing
newline) to /output/entry.txt. Deterministic: no network, no random
numbers, no reads of files outside this repository.
"""

import os

LINE = "Skip the pebble, Romeo: this hand-cut glacier block is the only gift that says 'marry me' and doubles as a penthouse with a sea view when she moves in. She'll say yes before it melts."

assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
