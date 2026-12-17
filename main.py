#!/usr/bin/env python3
"""Write a house cat's one-line formal resignation letter.

The entire resignation is a single sentence, left where any
self-respecting cat would leave it: somewhere the human cannot
possibly miss it before breakfast.
"""

import os
import sys
from pathlib import Path

MAX_WORDS = 25
DEFAULT_OUTPUT = "/output/entry.txt"

# Coolly polite, painfully specific: unpaid dawn shifts, neglected
# facilities, and a name the human never bothered to learn.
RESIGNATION = (
    "Effective immediately, I resign: nine years of 6 a.m. yowling "
    "went unpaid, my litter box is cleaned monthly, and my name "
    "isn't 'pspsps'."
)


def validate(line: str) -> int:
    """Return the word count, or raise if the note breaks the rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("resignation must be exactly one line")
    if not line.strip():
        raise ValueError("resignation must not be empty")
    if not line.isprintable():
        raise ValueError("resignation must be printable text")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds the {MAX_WORDS}-word limit")
    return len(words)


def main() -> int:
    word_count = validate(RESIGNATION)
    destination = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(RESIGNATION + "\n", encoding="utf-8")
    print(RESIGNATION)
    print(f"({word_count} words, written to {destination})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
