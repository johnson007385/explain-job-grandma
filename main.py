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

LINE = (
    "Grandma, I design phone apps, moving buttons so you don't "
    "accidentally buy a sofa when you meant to say hello."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
