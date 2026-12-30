#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to /output/entry.txt.

The joke: the keys aren't lost, they staged a walkout. After years of
being misused as a bottle opener, box cutter, lottery scratcher and
pocket-warmer, they locked themselves inside and unionized — so the
excuse below is a labour complaint, not an apology.
"""

import os

SENTENCE = (
    "After years as your bottle opener, box cutter, lottery scratcher, "
    "and back-pocket butt-warmer, we locked ourselves inside and unionized."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 characters"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, (
        "sentence must be a single line with no newline characters"
    )
    assert sum(SENTENCE.count(mark) for mark in ".!?") == 1, (
        "sentence must contain exactly one sentence-ending punctuation mark"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
