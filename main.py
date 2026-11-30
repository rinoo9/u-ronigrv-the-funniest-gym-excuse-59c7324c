#!/usr/bin/env python3
"""make.fun bounty entry: The Funniest Gym Excuse.

Writes one line - the funniest excuse for skipping the gym today -
to /output/entry.txt. Fully deterministic: no randomness, no time,
no network, no input.
"""

import os

ENTRY = (
    "I can't go to the gym today \u2014 my couch just whispered "
    "that it missed me, and I don't abandon family."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: the entry must be 1-200 chars of non-whitespace text.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry out of gate bounds"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
