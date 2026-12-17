#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence (20 words, 110 characters) to /output/entry.txt.
The line was picked from 24 drafted candidates: two shuffled batch
rankings by a proxy judge using the published criteria, then a weighted
rubric over the eight finalists (clarity > laugh > relatability >
originality > economy). Grandma is the protagonist — everyone knows her
fear of tapping the wrong button and accidentally buying something —
while the job itself (designing phone apps, placing the buttons) is
named in plain words before the sofa-versus-hello punchline lands.

No input, no network, no model call, no randomness: the same line on
every run, using only the Python standard library.
"""

import os
from pathlib import Path

LINE = (
    "Grandma, I design phone apps, moving buttons so you don't "
    "accidentally buy a sofa when you meant to say hello."
)

MAX_WORDS = 25


def validate(line: str) -> None:
    """Fail loudly if an edit ever breaks the contest rules.

    The entry must stay a single sentence of at most MAX_WORDS words on
    one line; catching a violation here beats silently writing an
    invalid entry.
    """
    if "\n" in line or line != line.strip():
        raise ValueError("entry must be one trimmed line")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry exceeds {MAX_WORDS} words")
    if not line.endswith((".", "!", "?")) or sum(
        line.count(mark) for mark in ".!?"
    ) != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
